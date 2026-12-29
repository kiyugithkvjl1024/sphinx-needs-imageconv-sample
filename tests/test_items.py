"""テスト仕様の各項目を一度実行し、全期待値を観測する。"""

from io import BytesIO
from pathlib import Path
import re
import sys
import time
import tkinter as tk

from PIL import Image, ImageOps
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tool import gui
from tool.engine import resized_size

EXTENSIONS = {"JPEG": ".jpg", "PNG": ".png", "WebP": ".webp"}
ROW_STATUS = {
    "未実行": "未処理",
    "成功": "成功",
    "画像が壊れているか読み込めません": "破損",
    "対応外の画像形式です": "非対応",
    "同名の出力先が存在します": "競合",
    "出力サイズが上限を超えています": "上限",
    "保存できません": "保存失敗",
}
SETTINGS_ERROR = {
    "対象ファイルを追加してください。": "入力",
    "既存の出力フォルダを選択してください。": "保存先",
    "品質は1～100の整数を入力してください。": "品質",
    "リサイズ値は1以上の整数を入力してください。": "サイズ",
}


def read_items():
    """テンプレートの1行1フィールド形式から項目を取得する。"""
    source = (ROOT / "docs/items.md").read_text(encoding="utf-8")
    items = []
    for body in re.findall(r"^```\{test\} [^\n]+\n(.*?)^```$", source, re.M | re.S):
        fields = re.findall(r"^:(\w+): (.+)$", body, re.M)
        item = dict(fields)
        if len(item) != len(fields) or not {"id", "case_no"} <= item.keys():
            raise ValueError(f"項目のフィールドが不正: {body}")
        items.append(item)
    if not items or len({item["id"] for item in items}) != len(items):
        raise ValueError("項目が空か、項目 ID が重複している")
    return items


def observe_unit(item):
    source_size = tuple(map(int, item["source_size"].split("x")))
    amount = None if item["amount"] == "空" else int(item["amount"])
    try:
        width, height = resized_size(source_size, item["mode"], amount)
    except ValueError as error:
        assert str(error) == "出力サイズが上限を超えています"
        return {"exp_size": "上限超過"}
    return {"exp_size": f"{width}x{height}"}


def make_image(path, fmt, *, orientation=None, offset=0):
    """透明部と画質による差を観測できる模様を持つ画像を生成する。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    alpha = fmt in ("PNG", "WebP")
    with Image.new("RGBA" if alpha else "RGB", (80, 40)) as image:
        pixels = image.load()
        for y in range(image.height):
            for x in range(image.width):
                colors = ((17 * x + 3 * y + offset) % 221, (5 * x + 13 * y) % 221, (x + 11 * y) % 221)
                pixels[x, y] = (*colors, 0 if x < 40 else 255) if alpha else colors
        options = {"lossless": True} if fmt == "WebP" else {}
        if orientation is not None:
            exif = image.getexif()
            exif[274] = orientation
            options["exif"] = exif
        image.save(path, format=fmt, **options)
    return path


def damaged_png(path):
    path.write_bytes(b"\x89PNG\r\n\x1a\n")
    return path


def prepare_fixture(name, src, dst, extension):
    """選択するファイル、選択するフォルダを返す。"""
    if name == "空":
        return (), None
    if name == "破損":
        return (damaged_png(src / "sample.png"),), None
    if name == "非対応":
        return (make_image(src / "sample.png", "BMP"),), None
    if name == "同名":
        return (
            make_image(src / "first" / "sample.png", "PNG"),
            make_image(src / "second" / "sample.png", "PNG", offset=37),
        ), None
    if name == "複数":
        return (make_image(src / "a.png", "PNG"), make_image(src / "b.png", "PNG", offset=37)), None
    if name == "回転":
        return (make_image(src / "rotation.jpg", "JPEG", orientation=6),), None
    if name == "混在":
        damaged_png(src / "01-broken.png")
        make_image(src / "02-unsupported.png", "BMP")
        make_image(src / "03-valid.png", "PNG")
        make_image(src / "nested" / "ignored.png", "PNG")
        return (), src
    if name in EXTENSIONS:
        return (make_image(src / f"sample{EXTENSIONS[name]}", name),), None
    if name in ("既存", "重複", "保存先なし", "クリア", "原本", "上限"):
        file = make_image(src / "sample.png", "PNG")
        if name == "既存":
            (dst / f"sample{extension}").write_bytes(b"existing-file")
        return (file,), src if name == "重複" else None
    raise ValueError(f"未定義の試料: {name}")


def files_under(folder):
    return {path: path.read_bytes() for path in folder.rglob("*") if path.is_file()}


def observe_image(path, source, item):
    fmt = item["fmt"]
    with Image.open(path) as result, Image.open(source) as original:
        result.load()
        width, height = result.size
        rgba = result.convert("RGBA")
        left = rgba.getpixel((width // 4, height // 2))
        right = rgba.getpixel((width * 3 // 4, height // 2))
        if left[3] < 255:
            alpha = "透過"
            if width >= 8:
                assert right[3] == 255
        elif fmt == "JPEG" and min(left[:3]) >= 245:
            alpha = "白"
        else:
            alpha = "不透明"

        # 品質入力欄の値がエンコーダーに反映されたか、別に保存した画像と照合する。
        image = ImageOps.exif_transpose(original).convert("RGBA")
        if image.size != result.size:
            image = image.resize(result.size, Image.Resampling.LANCZOS)
        if fmt == "JPEG":
            opaque = Image.new("RGB", image.size, "white")
            opaque.paste(image, mask=image.getchannel("A"))
            image = opaque
        if fmt == "PNG":
            assert result.convert("RGBA").tobytes() == image.tobytes()
        else:
            options = {"quality": int(item["quality"])}
            if fmt == "JPEG":
                options["subsampling"] = 0
            with BytesIO() as reference:
                image.save(reference, format=fmt, **options)
                reference.seek(0)
                with Image.open(reference) as encoded:
                    assert result.convert("RGBA").tobytes() == encoded.convert("RGBA").tobytes()
        observed_format = "WebP" if result.format == "WEBP" else result.format
        return f"{observed_format} {width}x{height}", alpha


@pytest.fixture
def gui_root():
    root = tk.Tk()
    errors = []
    def record_callback_error(_kind, error, trace):
        errors.append(error.with_traceback(trace))

    root.report_callback_exception = record_callback_error
    try:
        yield root, errors
    finally:
        root.destroy()


def set_combo(combo, value):
    combo.current(tuple(combo["values"]).index(value))
    combo.event_generate("<<ComboboxSelected>>")


def set_entry(entry, value):
    entry.delete(0, tk.END)
    if value != "空":
        entry.insert(0, value)


def drive_gui(root, item, selection, folder, dst, monkeypatch):
    app = gui.ImageConverterApp(root)
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror", lambda _, message, **kwargs: errors.append(message))
    if selection:
        monkeypatch.setattr(gui.filedialog, "askopenfilenames", lambda **kwargs: tuple(map(str, selection)))
        app.add_files_button.invoke()
    if folder is not None:
        monkeypatch.setattr(gui.filedialog, "askdirectory", lambda **kwargs: str(folder))
        app.add_folder_button.invoke()
    if item["fixture"] == "クリア":
        app.clear_button.invoke()

    set_combo(app.format_combo, item["fmt"])
    set_combo(app.mode_combo, item["mode"])
    if item["mode"] != "指定なし":
        set_entry(app.resize_entry, item["amount"])
    set_entry(app.quality_entry, item["quality"])
    if item["fixture"] != "保存先なし":
        monkeypatch.setattr(gui.filedialog, "askdirectory", lambda **kwargs: str(dst))
        app.output_button.invoke()

    app.convert_button.invoke()
    deadline = time.monotonic() + 10
    while app.busy:
        root.update()
        if time.monotonic() >= deadline:
            pytest.fail("変換処理が10秒以内に完了しない")
        time.sleep(0.005)
    root.update()
    rows = [app.tree.item(row, "values") for row in app.tree.get_children()]
    return rows, errors


def observe_external(item, tmp_path, monkeypatch, gui_root):
    root, callback_errors = gui_root
    src, dst = tmp_path / "入力 画像", tmp_path / "出力 画像"
    src.mkdir()
    if item["fixture"] == "原本":
        dst = src
    else:
        dst.mkdir()
    extension = EXTENSIONS[item["fmt"]]
    selection, folder = prepare_fixture(item["fixture"], src, dst, extension)
    source_before = files_under(src)
    output_before = files_under(dst)

    rows, errors = drive_gui(root, item, selection, folder, dst, monkeypatch)
    assert not callback_errors
    assert len(errors) <= 1
    assert files_under(src) == source_before
    output_after = files_under(dst)
    assert {path: output_after[path] for path in output_before} == output_before
    outputs = output_after.keys() - output_before.keys()

    expected_sources = list(selection)
    if folder is not None:
        expected_sources.extend(sorted((path for path in folder.iterdir() if path.is_file()), key=lambda p: p.name))
    if item["fixture"] == "クリア":
        expected_sources.clear()
    assert [Path(source) for source, _, _ in rows] == list(dict.fromkeys(expected_sources))

    opened = {}
    for source, status, output in rows:
        if ROW_STATUS[status] == "成功":
            path = dst / f"{Path(source).stem}{extension}"
            assert Path(output) == path
            assert path in outputs
            opened[path] = observe_image(path, Path(source), item)
        else:
            assert not output
    assert opened.keys() == outputs
    return {
        "exp_rows": "、".join(ROW_STATUS[status] for _, status, _ in rows) or "なし",
        "exp_files": str(len(outputs)),
        "exp_image": "、".join(image for image, _ in opened.values()) or "なし",
        "exp_alpha": "、".join(alpha for _, alpha in opened.values()) or "なし",
        "exp_error": "、".join(SETTINGS_ERROR[message] for message in errors) or "なし",
    }


@pytest.mark.parametrize("item", read_items(), ids=lambda item: item["id"])
def test_item(item, tmp_path, monkeypatch, request):
    expected = {key: value for key, value in item.items() if key.startswith("exp_")}
    if item["case_no"].startswith("U"):
        actual = observe_unit(item)
    else:
        actual = observe_external(item, tmp_path, monkeypatch, request.getfixturevalue("gui_root"))
    assert actual == expected

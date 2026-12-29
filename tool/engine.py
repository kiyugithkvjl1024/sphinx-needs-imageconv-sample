"""画像の読込、リサイズ、保存を担当する。"""

import os
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError

FORMATS = {"JPEG": ".jpg", "PNG": ".png", "WebP": ".webp"}
RESIZE_MODES = ("指定なし", "幅", "高さ", "倍率")
MAX_EDGE = 16_384
MAX_PIXELS = 40_000_000

SUCCESS = "成功"
BROKEN = "画像が壊れているか読み込めません"
UNSUPPORTED = "対応外の画像形式です"
CONFLICT = "同名の出力先が存在します"
TOO_LARGE = "出力サイズが上限を超えています"
SAVE_ERROR = "保存できません"


@dataclass(frozen=True)
class Settings:
    folder: Path
    format: str
    mode: str
    value: int | None
    quality: int


@dataclass(frozen=True)
class Result:
    status: str
    output: Path | None = None


def _round_dimension(numerator: int, denominator: int) -> int:
    return max(1, (2 * numerator + denominator) // (2 * denominator))


def resized_size(size: tuple[int, int], mode: str, value: int | None) -> tuple[int, int]:
    """縦横比を保ち、半端な画素を四捨五入する。"""
    width, height = size
    if mode not in RESIZE_MODES:
        raise ValueError("リサイズ方法が不正です")
    if mode != "指定なし":
        if type(value) is not int or value < 1:
            raise ValueError("リサイズ値は1以上の整数を入力してください。")
        if mode == "幅":
            width, height = value, _round_dimension(height * value, width)
        elif mode == "高さ":
            width, height = _round_dimension(width * value, height), value
        else:
            width, height = _round_dimension(width * value, 100), _round_dimension(height * value, 100)
    if max(width, height) > MAX_EDGE or width * height > MAX_PIXELS:
        raise ValueError(TOO_LARGE)
    return width, height


def _load(source: Path, settings: Settings) -> Image.Image | Result:
    try:
        with Image.open(source) as original:
            if original.format not in {"JPEG", "PNG", "WEBP"}:
                return Result(UNSUPPORTED)
            image = ImageOps.exif_transpose(original)
            try:
                size = resized_size(image.size, settings.mode, settings.value)
            except ValueError:
                return Result(TOO_LARGE)
            transparent = "A" in image.getbands() or "transparency" in image.info
            image = image.convert("RGBA" if transparent else "RGB")
            if size != image.size:
                image = image.resize(size, Image.Resampling.LANCZOS)
            if settings.format == "JPEG" and transparent:
                background = Image.new("RGB", image.size, "white")
                background.paste(image, mask=image.getchannel("A"))
                image = background
            image.info.clear()
            return image
    except (UnidentifiedImageError, Image.DecompressionBombError, OSError, SyntaxError, ValueError):
        return Result(BROKEN)


def _save(image: Image.Image, output: Path, settings: Settings) -> Result:
    params = {"quality": settings.quality} if settings.format != "PNG" else {}
    if settings.format == "JPEG":
        params["subsampling"] = 0
    try:
        handle = output.open("xb")
    except FileExistsError:
        return Result(CONFLICT)
    except OSError:
        return Result(SAVE_ERROR)

    created = None
    try:
        with handle:
            created = os.fstat(handle.fileno())
            image.save(handle, format=settings.format.upper(), **params)
    except (OSError, ValueError):
        try:
            if created is not None and os.path.samestat(created, output.lstat()):
                output.unlink()
        except OSError:
            pass
        return Result(SAVE_ERROR)
    return Result(SUCCESS, output)


def convert_image(source: Path, settings: Settings) -> Result:
    """元の画像を保護し、結果を1件返す。"""
    output = settings.folder / (source.stem + FORMATS[settings.format])
    image = _load(source, settings)
    if isinstance(image, Result):
        return image
    with image:
        return _save(image, output, settings)

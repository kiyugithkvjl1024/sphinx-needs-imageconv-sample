"""Windows向けのTkデスクトップ画面。"""

import os
from pathlib import Path
from queue import Empty, Queue
from threading import Thread
import tkinter as tk
from tkinter import filedialog, font, messagebox, ttk

from .engine import BROKEN, CONFLICT, FORMATS, RESIZE_MODES, SAVE_ERROR, SUCCESS, TOO_LARGE, UNSUPPORTED
from .engine import Result, Settings, convert_image


class ImageConverterApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("画像一括変換")
        self.root.geometry("920x560")
        self.root.minsize(660, 440)
        self.root.protocol("WM_DELETE_WINDOW", self._close)
        self.format_var = tk.StringVar(root, "JPEG")
        self.mode_var = tk.StringVar(root, "指定なし")
        self.resize_var = tk.StringVar(root)
        self.quality_var = tk.StringVar(root, "90")
        self.output_var = tk.StringVar(root)
        self.status_var = tk.StringVar(root, "ファイルまたはフォルダを追加してください。")
        self.paths: dict[str, Path] = {}
        self.busy = False
        self._results: Queue[tuple[str, Result] | Exception | None] = Queue()
        self._success = 0
        self._finished = 0
        self._build()
        self.mode_var.trace_add("write", self._update_controls)
        self._update_controls()

    def _build(self):
        content = ttk.Frame(self.root, padding=16)
        content.grid(sticky="nsew")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        content.columnconfigure(0, weight=1)
        content.rowconfigure(1, weight=1)

        actions = ttk.Frame(content)
        actions.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        self.add_files_button = ttk.Button(actions, text="ファイルを追加…", command=self._pick_files)
        self.add_folder_button = ttk.Button(actions, text="フォルダを追加…", command=self._pick_folder)
        self.clear_button = ttk.Button(actions, text="一覧をクリア", command=self._clear)
        for column, button in enumerate((self.add_files_button, self.add_folder_button, self.clear_button)):
            button.grid(row=0, column=column, padx=(0, 8))

        table = ttk.Frame(content)
        table.grid(row=1, column=0, sticky="nsew")
        table.columnconfigure(0, weight=1)
        table.rowconfigure(0, weight=1)
        self.tree = ttk.Treeview(table, columns=("source", "status", "output"), show="headings")
        tree_font = ttk.Style(self.root).lookup("Treeview", "font") or "TkDefaultFont"
        measure = font.Font(root=self.root, font=tree_font).measure
        result_width = max(measure(text) for text in (BROKEN, UNSUPPORTED, CONFLICT, TOO_LARGE, SAVE_ERROR)) + 20
        for key, label, width, stretch in (
            ("source", "元のファイル", 260, True),
            ("status", "結果", result_width, False),
            ("output", "出力ファイル", 260, True),
        ):
            self.tree.heading(key, text=label)
            self.tree.column(key, width=width, minwidth=120, stretch=stretch)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vertical = ttk.Scrollbar(table, orient="vertical", command=self.tree.yview)
        horizontal = ttk.Scrollbar(table, orient="horizontal", command=self.tree.xview)
        self.tree.configure(xscrollcommand=horizontal.set, yscrollcommand=vertical.set)
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")

        settings = ttk.LabelFrame(content, text="変換設定", padding=12)
        settings.grid(row=2, column=0, sticky="ew", pady=(12, 8))
        settings.columnconfigure(1, weight=1)
        ttk.Label(settings, text="保存先").grid(row=0, column=0, padx=(0, 8), sticky="w")
        ttk.Entry(settings, textvariable=self.output_var, state="readonly").grid(row=0, column=1, sticky="ew")
        self.output_button = ttk.Button(settings, text="参照…", command=self._pick_output)
        self.output_button.grid(row=0, column=2, padx=(8, 0))
        options = ttk.Frame(settings)
        options.grid(row=1, column=0, columnspan=3, pady=(12, 0), sticky="w")
        self.format_combo = ttk.Combobox(options, textvariable=self.format_var, values=tuple(FORMATS), width=7)
        self.mode_combo = ttk.Combobox(options, textvariable=self.mode_var, values=RESIZE_MODES, width=8)
        self.resize_entry = ttk.Entry(options, textvariable=self.resize_var, width=7)
        self.quality_entry = ttk.Entry(options, textvariable=self.quality_var, width=5)
        for column, (label, widget) in enumerate((
            ("形式", self.format_combo), ("リサイズ", self.mode_combo),
            ("値 (px / %)", self.resize_entry), ("品質 (1～100)", self.quality_entry),
        )):
            ttk.Label(options, text=label).grid(row=0, column=2 * column, padx=(0, 4))
            widget.grid(row=0, column=2 * column + 1, padx=(0, 12))
        ttk.Label(settings, text="PNGにも品質の入力は必要です。PNGの圧縮には反映されません。").grid(
            row=2, column=0, columnspan=3, pady=(8, 0), sticky="w"
        )

        footer = ttk.Frame(content)
        footer.grid(row=3, column=0, sticky="ew")
        footer.columnconfigure(0, weight=1)
        ttk.Label(footer, textvariable=self.status_var).grid(row=0, column=0, sticky="w", padx=(0, 8))
        self.convert_button = ttk.Button(footer, text="一括変換", command=self._start)
        self.convert_button.grid(row=0, column=1, sticky="e")

    def _update_controls(self, *_):
        normal = "disabled" if self.busy else "normal"
        for widget in (self.add_files_button, self.add_folder_button, self.clear_button,
                       self.output_button, self.convert_button, self.quality_entry):
            widget.configure(state=normal)
        for combo in (self.format_combo, self.mode_combo):
            combo.configure(state="disabled" if self.busy else "readonly")
        self.resize_entry.configure(state="disabled" if self.mode_var.get() == "指定なし" else normal)

    def _error(self, text):
        messagebox.showerror("画像一括変換", text, parent=self.root)

    def _pick_files(self):
        paths = filedialog.askopenfilenames(parent=self.root, title="変換するファイルを選択")
        if paths:
            self._add(paths)

    def _pick_folder(self):
        folder = filedialog.askdirectory(parent=self.root, title="入力フォルダを選択", mustexist=True)
        if not folder:
            return
        try:
            paths = sorted((p for p in Path(folder).iterdir() if p.is_file()),
                           key=lambda p: (p.name.casefold(), p.name))
        except OSError:
            self._error("入力フォルダを読み込めません。")
            return
        self._add(paths)

    def _pick_output(self):
        folder = filedialog.askdirectory(parent=self.root, title="保存先フォルダを選択", mustexist=True)
        if folder:
            self.output_var.set(folder)

    def _add(self, paths):
        for path in paths:
            # 親フォルダやシンボリックリンクの表記差を重複として扱う。
            source = Path(os.path.abspath(path))
            key = os.path.normcase(os.path.realpath(source))
            if key not in self.paths:
                self.paths[key] = source
                self.tree.insert("", "end", iid=key, values=(str(source), "未実行", ""))
        self.status_var.set(f"対象 {len(self.paths)} 件")

    def _clear(self):
        self.tree.delete(*self.tree.get_children())
        self.paths.clear()
        self.status_var.set("ファイルまたはフォルダを追加してください。")

    def _settings(self) -> Settings | None:
        if not self.paths:
            self._error("対象ファイルを追加してください。")
            return None
        folder = self.output_var.get()
        if not folder or not Path(folder).is_dir():
            self._error("既存の出力フォルダを選択してください。")
            return None
        quality = _positive_integer(self.quality_var.get())
        if quality is None or quality > 100:
            self._error("品質は1～100の整数を入力してください。")
            return None
        mode = self.mode_var.get()
        value = _positive_integer(self.resize_var.get())
        if mode != "指定なし" and value is None:
            self._error("リサイズ値は1以上の整数を入力してください。")
            return None
        return Settings(Path(folder), self.format_var.get(), mode, value, quality)

    def _start(self):
        settings = self._settings()
        if settings is None:
            return
        self.busy = True
        self._success = self._finished = 0
        self._update_controls()
        for key, path in self.paths.items():
            self.tree.item(key, values=(str(path), "処理待ち", ""))
        self.status_var.set(f"変換中 0 / {len(self.paths)}")
        Thread(target=self._run, args=(tuple(self.paths.items()), settings), daemon=True).start()
        self.root.after(30, self._poll)

    def _run(self, paths, settings):
        try:
            for key, source in paths:
                self._results.put((key, convert_image(source, settings)))
        except Exception as error:
            self._results.put(error)
        finally:
            self._results.put(None)

    def _poll(self):
        try:
            while True:
                result = self._results.get_nowait()
                if result is None:
                    self.busy = False
                    self._update_controls()
                    pending = len(self.paths) - self._finished
                    summary = f"成功 {self._success} 件 ／ 失敗 {self._finished - self._success} 件"
                    self.status_var.set(summary if not pending else f"{summary} ／ 中断 {pending} 件")
                    return
                if isinstance(result, Exception):
                    for key, path in self.paths.items():
                        if self.tree.set(key, "status") == "処理待ち":
                            self.tree.item(key, values=(str(path), "中断", ""))
                    self._error("予期しないエラーで変換を中断しました。")
                    continue
                key, record = result
                self._finished += 1
                self._success += record.status == SUCCESS
                self.tree.item(key, values=(str(self.paths[key]), record.status, str(record.output or "")))
                self.status_var.set(f"変換中 {self._finished} / {len(self.paths)}")
        except Empty:
            self.root.after(30, self._poll)

    def _close(self):
        if self.busy:
            self._error("一括変換が完了するまでお待ちください。")
        else:
            self.root.destroy()


def _positive_integer(text: str) -> int | None:
    text = text.strip()
    if not text.isdecimal():
        return None
    try:
        value = int(text)
    except ValueError:
        return None
    return value if value > 0 else None


def main():
    root = tk.Tk()
    ImageConverterApp(root)
    root.mainloop()

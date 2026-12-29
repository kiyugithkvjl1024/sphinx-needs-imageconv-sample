"""同じ原稿・実装でテストから監査までを一続きに実行する。"""

from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory
import tkinter
from xml.etree import ElementTree

from PIL import __version__ as pillow_version

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "docs"))
import audit


def run(*args):
    subprocess.run([sys.executable, *args], check=True, cwd=ROOT)


def main():
    scope = audit.current_scope()
    print(scope, flush=True)
    build = ROOT / "_build"
    build.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=build) as temp:
        junit = Path(temp) / "junit.xml"
        run("-m", "pytest", "tests", f"--junitxml={junit}")
        if not list(ElementTree.parse(junit).iter("testcase")):
            raise SystemExit("テスト結果が空である")
        audit.current_scope.cache_clear()
        if scope != audit.current_scope():
            raise SystemExit("実行中に版が変わったため、結果を採用しない")
        junit.replace(build / "junit.xml")
    env = (f"{platform.system()}、Python {platform.python_version()}、"
           f"Tk {tkinter.TkVersion}、Pillow {pillow_version}")
    run("docs/report.py", "_build/junit.xml", env)
    run("-m", "sphinx", "-E", "-a", "-W", "-b", "html", "docs", "_build/html")
    run("docs/audit.py", "_build/html/needs.json")
    audit.current_scope.cache_clear()
    if scope != audit.current_scope():
        raise SystemExit("検証中に版が変わったため、再実行が必要である")


if __name__ == "__main__":
    main()

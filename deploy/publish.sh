#!/bin/sh
# 版別報告書の現行結果を監査し、成功後だけ常設サービスの参照先を切り替える。
set -eu
cd "$(dirname "$0")/.."
umask 077
base="$HOME/.local/share/sphinx-needs-imageconv-sample"
mkdir -p "$base"
release=$(mktemp -d "$base/release.XXXXXXXX")
.venv/bin/python -m sphinx -E -a -W -b html -d "$release/doctrees" docs "$release/html"
.venv/bin/python docs/audit.py "$release/html/needs.json"
test -s "$release/html/index.html"
test -z "$(find "$release/html" -type l -print -quit)"
ln -s "$release/html" "$release/next"
mv -Tf "$release/next" "$base/current"
printf '配信対象 %s\n' "$release/html"

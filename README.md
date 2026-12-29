# 画像一括変換ツールと Sphinx-Needs の実例

Windows デスクトップ向けの Python / Tk アプリで静止画を一括変換する。テスト項目の原稿が pytest の入力になり、同じ項目に実行結果と要求・仕様・設計・実装のリンクが付く。

## 起動する

Python 3.11 以降で Tcl/Tk を含む環境を用意し、リポジトリ直下で実行する。以下は Windows PowerShell の例である。

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m tool
```

1. 「ファイルを追加」または「フォルダを追加」で対象を集める。フォルダからは直下の全ファイルを名前順で取り込む。重複したパスは1件にまとめる。
2. 「参照」で既存の出力フォルダを選び、形式、リサイズ方法、品質を指定する。幅・高さの単位は px、倍率は % である。
3. 「一括変換」を押す。結果列に成功または理由が表示される。出力名は元の基底名に .jpg、.png、.webp を付けたものである。同名の出力がある場合は上書きせず次に進む。

入力は実形式が JPEG、PNG、WebP の静止画である。JPEG の透明部分は白になる。品質は 1〜100 の整数とし、PNG の符号化には使わない。EXIF の向きを補正し、メタデータの引き継ぎは保証しない。出力は一辺 16,384 px、総画素数 4,000 万までとする。

## 文書を読む

テストを再実行せず、同梱の報告書から HTML と網羅性判定を再構築できる。以下の `python` は仮想環境のものを使う。

```sh
python -m sphinx -E -a -W -b html docs _build/html
python docs/audit.py _build/html/needs.json
```

`_build/html/index.html` が入口である。例えば「E4 失敗時の処理」の「上書きの防止」では、原本・既存出力・先行した変換結果を区別し、各項目から検証対象と結果をたどれる。

| 文書 | 原稿 |
| --- | --- |
| 要求仕様書・仕様書 | [要求](docs/requirements.md) ・ [仕様](docs/spec.md) |
| 設計書・実装対応表 | [設計](docs/design.md) ・ [実装](docs/implementation.md) |
| テスト仕様書 | [共通設定](docs/index.md) ・ [機能別の観点](docs/features/) ・ [項目](docs/items.md) |
| 網羅性確認 | [判定とマトリックス](docs/coverage.md) |
| テスト報告書 | [版別一覧](docs/report.md) ・ [初回公開版](docs/report_5185fa2d649a.md) |

## 再試験と報告書の更新

```powershell
.\.venv\Scripts\python.exe verify.py
```

Linux で画面がない場合は、Tk、Xvfb、xauth を利用できる環境で次を実行する。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
xvfb-run -a .venv/bin/python verify.py
```

[verify.py](verify.py) は一時ディレクトリに新しい JUnit XML を生成し、版を再確認してから報告書を更新する。続いて警告をエラーとする HTML ビルドと監査を行う。テスト失敗時には報告書を更新しない。版の算出対象は [testspec.toml](docs/testspec.toml) にある。同じベース Ver は1冊を更新し、ベース Ver が変わると過去版を固定する。過去の XML の手動流用は避ける。

外部テストでは Tk のボタン・入力欄と実ファイルを使い、選択と通知のダイアログだけを置き換える。一時フォルダ内で試料を生成し、実行後は原本と既存ファイルのバイト列、復号した画素、寸法、出力名と一覧を照合する。初回公開の実行環境は Linux の仮想画面であり、Windows 実機での確認は残る。

## 配信

[公開スクリプト](deploy/publish.sh) は Linux 上で再ビルドと監査に成功した版だけを `~/.local/share/sphinx-needs-imageconv-sample/current` に切り替える。[ユーザーサービス](deploy/sphinx-needs-imageconv-sample.service) がループバックの 18377 番で配信し、Tailscale Serve の HTTPS 8447 番から tailnet 内だけに転送する。新しい版への切り替えは `sh deploy/publish.sh` で行う。旧版は同じ親ディレクトリに残る。HTML、原稿のコピー、needs.json、ダウンロード用の実装も配信に含む。

## スキルの実地試験

[再現できた問題、判断を補った箇所、テンプレート改善案](SKILL-FEEDBACK.md)

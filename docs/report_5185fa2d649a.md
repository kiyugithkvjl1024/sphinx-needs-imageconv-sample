---
orphan: true
---

# テスト報告書（ベース Ver 5185fa2d649a）

## 表紙

| 項目 | 内容 |
| --- | --- |
| 区分 | 現行版 |
| 土台のテスト仕様書 Ver | 5185fa2d649a |
| テスト対象 Ver | 4f9be6bf5306 |
| テスト方針 | 寸法境界は整数計算で切り分ける。外部テストは選択・通知ダイアログを代替し、Tk の操作結果と実ファイルを照合する。 |
| テスト範囲 | ファイル収集、形式変換、リサイズ、品質、設定の検査、競合保護、失敗後の継続と結果一覧。単体テスト 8件、外部テスト 46件。組み合わせの省略 0件。 |
| 実行日時 | 2026-12-30 07:43+09:00 |
| 実行環境 | Linux、Python 3.14.4、Tk 8.6、Pillow 12.1.1 |
| 結果 | 合格 54件、不合格 0件、実行エラー 0件、未実施 0件、対象外 0件 |

(report-5185fa2d649a-common)=
## 共通設定

| 条件 | 共通値 | 備考 |
| --- | --- | --- |
| 入力寸法（px） | 項目ごとに指定 | 単体テストの幅と高さは画像を確保せず整数で渡す。 |
| 試料 | PNG | 外部テストの初期状態はファイル1枚を追加し、空の出力先を選択した状態である。 |
| 出力形式 | JPEG |  |
| リサイズ方法 | 指定なし |  |
| 指定値 | 空 | 幅と高さは px、倍率は % で指定する。「空」は未入力である。 |
| 品質 | 90 | PNG でも入力範囲は同じである。 |

## U1　寸法計算（単体テスト）

### 端数の扱い

**テスト目的**　計算後の辺が最小値を下回らず、半端な画素を正しく丸める。

**テスト内容**　幅を 1 px に固定し、元の縦横比から求まる高さを比較する。

#### 観点表

| 観点 | 値 | U1-01 | U1-02 | U1-03 | U1-04 | 補足 |
| --- | --- | --- | --- | --- | --- | --- |
| 丸め位置 | 最小値未満 | ○ |  |  |  |  |
|  | 半分未満 |  | ○ |  |  |  |
|  | ちょうど半分 |  |  | ○ |  |  |
|  | 半分超 |  |  |  | ○ |  |

**選定理由**　整数部が偶数の 2.5 を含め、偶数丸めと四捨五入を区別する。0.1 では 0 px への切り捨てを検出する。

#### 項目表

**共通の条件**　リサイズ方法　幅 ／ 指定値　1

| No. | 入力・条件 | 期待値 | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- |
|  | 入力寸法（px） | 計算後の寸法（px）または例外 | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`U1-01 <TC_MIN>` | 10x1 | 1x1 | <a id="UR_MIN"></a>合格 | — | 4f9be6bf5306 |
| {need}`U1-02 <TC_DOWN>` | 10x24 | 1x2 | <a id="UR_DOWN"></a>合格 | — | 4f9be6bf5306 |
| {need}`U1-03 <TC_HALF>` | 10x25 | 1x3 | <a id="UR_HALF"></a>合格 | — | 4f9be6bf5306 |
| {need}`U1-04 <TC_UP>` | 10x26 | 1x3 | <a id="UR_UP"></a>合格 | — | 4f9be6bf5306 |

### 寸法上限

**テスト目的**　長辺と面積の各上限を含み、直上を拒否する。

**テスト内容**　片方の制限だけに達する寸法を渡し、戻り値または例外を確認する。

#### 観点表

| 観点 | 値 | U1-05 | U1-06 | U1-07 | U1-08 | 補足 |
| --- | --- | --- | --- | --- | --- | --- |
| 制限の種類 | 長辺 | ○ | ○ |  |  |  |
|  | 面積 |  |  | ○ | ○ |  |
| 境界位置 | 上限一致 | ○ |  | ○ |  |  |
|  | 直上 |  | ○ |  | ○ |  |

**選定理由**　細い画像では面積が、横長の画像では長辺が制限に触れない。各制限の比較演算子と検査漏れを個別に検出する。

#### 項目表

| No. | 入力・条件 | 期待値 | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- |
|  | 入力寸法（px） | 計算後の寸法（px）または例外 | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`U1-05 <TC_EDGE_MAX>` | 16384x1 | 16384x1 | <a id="UR_EDGE_MAX"></a>合格 | — | 4f9be6bf5306 |
| {need}`U1-06 <TC_EDGE_OVER>` | 16385x1 | 上限超過 | <a id="UR_EDGE_OVER"></a>合格 | — | 4f9be6bf5306 |
| {need}`U1-07 <TC_AREA_MAX>` | 8000x5000 | 8000x5000 | <a id="UR_AREA_MAX"></a>合格 | — | 4f9be6bf5306 |
| {need}`U1-08 <TC_AREA_OVER>` | 8000x5001 | 上限超過 | <a id="UR_AREA_OVER"></a>合格 | — | 4f9be6bf5306 |

## E1　入力一覧（外部テスト）

### 選択と消去

**テスト目的**　選択の重なりや消去がそのまま変換件数に反映される。

**テスト内容**　追加方法を変えて変換し、元のパスの順序、各行の状態と新規保存数を確認する。

#### 観点表

| 観点 | 値 | E1-01 | E1-02 | E1-03 | E1-04 | 補足 |
| --- | --- | --- | --- | --- | --- | --- |
| 一覧の作り方 | 複数ファイル | ○ |  |  |  |  |
|  | フォルダのみ |  | ○ |  |  |  |
|  | ファイルとフォルダの重複 |  |  | ○ |  |  |
|  | 追加後に消去 |  |  |  | ○ |  |

**選定理由**　同時選択とフォルダ走査の違い、重複した行の二重処理、消去した対象の残留を見分ける。

#### 項目表

| No. | 入力・条件 | 期待値 |  |  |  |  | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 試料 | 設定エラーの箇所 | 一覧の結果（追加順） | 新規保存数 | 保存形式と寸法（px） | 左側の画素 | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E1-01 <TC_FILES>` | 複数 | なし | 成功、成功 | 2件 | JPEG 80x40、JPEG 80x40 | 白、白 | <a id="ER_FILES"></a>合格 | — | 4f9be6bf5306 |
| {need}`E1-02 <TC_FOLDER>` | 混在 | なし | 破損、非対応、成功 | 1件 | JPEG 80x40 | 白 | <a id="ER_FOLDER"></a>合格 | — | 4f9be6bf5306 |
| {need}`E1-03 <TC_UNIQUE>` | 重複 | なし | 成功 | 1件 | JPEG 80x40 | 白 | <a id="ER_UNIQUE"></a>合格 | — | 4f9be6bf5306 |
| {need}`E1-04 <TC_CLEAR>` | クリア | 入力 | なし | 0件 | なし | なし | <a id="ER_CLEAR"></a>合格 | — | 4f9be6bf5306 |

## E2　画像変換（外部テスト）

### 形式と透明度

**テスト目的**　形式の組み合わせごとに、透明部分が白地または透過として保存される。

**テスト内容**　変換後の実形式、寸法と画素を読み戻し、拡張子と照合する。

#### 観点表

| 観点 | 値 | E2-01 | E2-02 | E2-03 | E2-04 | E2-05 | E2-06 | E2-07 | E2-08 | E2-09 | 補足 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 元の形式 | JPEG | ○ | ○ | ○ |  |  |  |  |  |  |  |
|  | PNG |  |  |  | ○ | ○ | ○ |  |  |  |  |
|  | WebP |  |  |  |  |  |  | ○ | ○ | ○ |  |
| 出力形式 | JPEG | ○ |  |  | ○ |  |  | ○ |  |  |  |
|  | PNG |  | ○ |  |  | ○ |  |  | ○ |  |  |
|  | WebP |  |  | ○ |  |  | ○ |  |  | ○ |  |

**選定理由**　不透明な写真と透過を持つ二形式を使う。同形式への保存も含め、読込経路に依存する透明度の消失や白合成の漏れを検出する。

#### 項目表

**共通の条件**　{ref}`共通設定 <report-5185fa2d649a-common>`

**共通の期待値**　設定エラーの箇所　なし ／ 一覧の結果（追加順）　成功 ／ 新規保存数　1件

| No. | 入力・条件 |  | 期待値 |  | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | 試料 | 出力形式 | 保存形式と寸法（px） | 左側の画素 | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E2-01 <TC_JPEG_JPEG>` | JPEG | — | JPEG 80x40 | 不透明 | <a id="ER_JPEG_JPEG"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-02 <TC_JPEG_PNG>` | JPEG | PNG | PNG 80x40 | 不透明 | <a id="ER_JPEG_PNG"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-03 <TC_JPEG_WEBP>` | JPEG | WebP | WebP 80x40 | 不透明 | <a id="ER_JPEG_WEBP"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-04 <TC_PNG_JPEG>` | — | — | JPEG 80x40 | 白 | <a id="ER_PNG_JPEG"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-05 <TC_PNG_PNG>` | — | PNG | PNG 80x40 | 透過 | <a id="ER_PNG_PNG"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-06 <TC_PNG_WEBP>` | — | WebP | WebP 80x40 | 透過 | <a id="ER_PNG_WEBP"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-07 <TC_WEBP_JPEG>` | WebP | — | JPEG 80x40 | 白 | <a id="ER_WEBP_JPEG"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-08 <TC_WEBP_PNG>` | WebP | PNG | PNG 80x40 | 透過 | <a id="ER_WEBP_PNG"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-09 <TC_WEBP_WEBP>` | WebP | WebP | WebP 80x40 | 透過 | <a id="ER_WEBP_WEBP"></a>合格 | — | 4f9be6bf5306 |

### 縦横比の維持

**テスト目的**　指定した辺と倍率が出力の両辺に反映される。

**テスト内容**　横長の透過画像を変換し、寸法と左右の画素を比較する。

#### 観点表

| 観点 | 値 | E2-10 | E2-11 | E2-12 | E2-13 | 補足 |
| --- | --- | --- | --- | --- | --- | --- |
| リサイズ方法 | 指定なし | ○ |  |  |  |  |
|  | 幅 |  | ○ |  |  |  |
|  | 高さ |  |  | ○ |  |  |
|  | 倍率 |  |  |  | ○ |  |

**選定理由**　幅と高さに同じ数値を与え、参照する辺の逆転を見分ける。倍率は 100 % を超える値で拡大も確認する。

#### 項目表

**共通の条件**　{ref}`共通設定 <report-5185fa2d649a-common>` ／ 出力形式　PNG

**共通の期待値**　設定エラーの箇所　なし ／ 一覧の結果（追加順）　成功 ／ 新規保存数　1件 ／ 左側の画素　透過

| No. | 入力・条件 |  | 期待値 | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | リサイズ方法 | 指定値 | 保存形式と寸法（px） | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E2-10 <TC_KEEP>` | — | — | PNG 80x40 | <a id="ER_KEEP"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-11 <TC_WIDTH>` | 幅 | 30 | PNG 30x15 | <a id="ER_WIDTH"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-12 <TC_HEIGHT>` | 高さ | 30 | PNG 60x30 | <a id="ER_HEIGHT"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-13 <TC_SCALE>` | 倍率 | 125 | PNG 100x50 | <a id="ER_SCALE"></a>合格 | — | 4f9be6bf5306 |

### 向きの補正

**テスト目的**　表示上の縦横に従って寸法が決まる。

**テスト内容**　JPEG を PNG に保存し、出力の縦横と画素配置を照合する。

#### 観点表

| 観点 | 値 | E2-14 | E2-15 | 補足 |
| --- | --- | --- | --- | --- |
| 向き情報 | なし | ○ |  |  |
|  | 右に90度 |  | ○ |  |

**選定理由**　同じ格納寸法で向きだけを変え、転置を省いた処理を検出する。

#### 項目表

**共通の条件**　出力形式　PNG

**共通の期待値**　設定エラーの箇所　なし ／ 一覧の結果（追加順）　成功 ／ 新規保存数　1件 ／ 左側の画素　不透明

| No. | 入力・条件 | 期待値 | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- |
|  | 試料 | 保存形式と寸法（px） | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E2-14 <TC_PLAIN>` | JPEG | PNG 80x40 | <a id="ER_PLAIN"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-15 <TC_ROTATE>` | 回転 | PNG 40x80 | <a id="ER_ROTATE"></a>合格 | — | 4f9be6bf5306 |

### 品質の両端

**テスト目的**　品質の下限と上限を許容し、形式に応じて反映する。

**テスト内容**　JPEG 試料を保存して復号し、指定品質で別に符号化した画像、または PNG の場合は元の画素と比較する。

#### 観点表

| 観点 | 値 | E2-16 | E2-17 | E2-18 | E2-19 | E2-20 | E2-21 | 補足 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 出力形式 | JPEG | ○ | ○ |  |  |  |  |  |
|  | PNG |  |  | ○ | ○ |  |  |  |
|  | WebP |  |  |  |  | ○ | ○ |  |
| 品質の位置 | 下限 | ○ |  | ○ |  | ○ |  |  |
|  | 上限 |  | ○ |  | ○ |  | ○ |  |

**選定理由**　異なる品質で画素差が出る模様を選び、既定値への固定や、可逆な PNG に対する意図しない画質変更を検出する。

#### 項目表

**共通の条件**　{ref}`共通設定 <report-5185fa2d649a-common>` ／ 試料　JPEG

**共通の期待値**　設定エラーの箇所　なし ／ 一覧の結果（追加順）　成功 ／ 新規保存数　1件 ／ 左側の画素　不透明

| No. | 入力・条件 |  | 期待値 | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | 出力形式 | 品質 | 保存形式と寸法（px） | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E2-16 <TC_Q_JPEG1>` | — | 1 | JPEG 80x40 | <a id="ER_Q_JPEG1"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-17 <TC_Q_JPEG100>` | — | 100 | JPEG 80x40 | <a id="ER_Q_JPEG100"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-18 <TC_Q_PNG1>` | PNG | 1 | PNG 80x40 | <a id="ER_Q_PNG1"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-19 <TC_Q_PNG100>` | PNG | 100 | PNG 80x40 | <a id="ER_Q_PNG100"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-20 <TC_Q_WEBP1>` | WebP | 1 | WebP 80x40 | <a id="ER_Q_WEBP1"></a>合格 | — | 4f9be6bf5306 |
| {need}`E2-21 <TC_Q_WEBP100>` | WebP | 100 | WebP 80x40 | <a id="ER_Q_WEBP100"></a>合格 | — | 4f9be6bf5306 |

## E3　開始前の検査（外部テスト）

### 選択の不足

**テスト目的**　不足する選択を通知し、保存を開始しない。

**テスト内容**　画像または保存先を選ばずに実行し、通知と一覧を確認する。

#### 観点表

| 観点 | 値 | E3-01 | E3-02 | 補足 |
| --- | --- | --- | --- | --- |
| 不足箇所 | 入力 | ○ |  |  |
|  | 保存先 |  | ○ |  |

**選定理由**　一方だけを未選択にして、先に実施する検査で別の不備が隠れないようにする。

#### 項目表

**共通の期待値**　新規保存数　0件 ／ 保存形式と寸法（px）　なし ／ 左側の画素　なし

| No. | 入力・条件 | 期待値 |  | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | 試料 | 設定エラーの箇所 | 一覧の結果（追加順） | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E3-01 <TC_EMPTY>` | 空 | 入力 | なし | <a id="ER_EMPTY"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-02 <TC_DEST>` | 保存先なし | 保存先 | 未処理 | <a id="ER_DEST"></a>合格 | — | 4f9be6bf5306 |

### リサイズ値の不備

**テスト目的**　値が必要な各方法で空欄、ゼロ、小数を拒否する。

**テスト内容**　リサイズ値を変えて実行し、設定エラーと元の行が未実行のままであることを確認する。

#### 観点表

| 観点 | 値 | E3-03 | E3-04 | E3-05 | E3-06 | E3-07 | E3-08 | E3-09 | E3-10 | E3-11 | 補足 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| リサイズ方法 | 幅 | ○ | ○ | ○ |  |  |  |  |  |  |  |
|  | 高さ |  |  |  | ○ | ○ | ○ |  |  |  |  |
|  | 倍率 |  |  |  |  |  |  | ○ | ○ | ○ |  |
| 入力の不備 | 空欄 | ○ |  |  | ○ |  |  | ○ |  |  |  |
|  | ゼロ |  | ○ |  |  | ○ |  |  | ○ |  |  |
|  | 小数 |  |  | ○ |  |  | ○ |  |  | ○ |  |

**選定理由**　未指定とゼロの混同、小数の切り捨て、倍率だけの検査漏れを区別する。

#### 項目表

**共通の条件**　{ref}`共通設定 <report-5185fa2d649a-common>`

**共通の期待値**　一覧の結果（追加順）　未処理 ／ 新規保存数　0件 ／ 保存形式と寸法（px）　なし ／ 左側の画素　なし

| No. | 入力・条件 |  | 期待値 | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | リサイズ方法 | 指定値 | 設定エラーの箇所 | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E3-03 <TC_W_BLANK>` | 幅 | — | サイズ | <a id="ER_W_BLANK"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-04 <TC_W_ZERO>` | 幅 | 0 | サイズ | <a id="ER_W_ZERO"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-05 <TC_W_DEC>` | 幅 | 1.5 | サイズ | <a id="ER_W_DEC"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-06 <TC_H_BLANK>` | 高さ | — | サイズ | <a id="ER_H_BLANK"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-07 <TC_H_ZERO>` | 高さ | 0 | サイズ | <a id="ER_H_ZERO"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-08 <TC_H_DEC>` | 高さ | 1.5 | サイズ | <a id="ER_H_DEC"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-09 <TC_S_BLANK>` | 倍率 | — | サイズ | <a id="ER_S_BLANK"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-10 <TC_S_ZERO>` | 倍率 | 0 | サイズ | <a id="ER_S_ZERO"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-11 <TC_S_DEC>` | 倍率 | 1.5 | サイズ | <a id="ER_S_DEC"></a>合格 | — | 4f9be6bf5306 |

### 品質の範囲外

**テスト目的**　品質の範囲と整数制限を判定する。

**テスト内容**　品質を変更して実行し、通知と新規保存数を確認する。

#### 観点表

| 観点 | 値 | E3-12 | E3-13 | E3-14 | E3-15 | 補足 |
| --- | --- | --- | --- | --- | --- | --- |
| 不正な品質 | 下限未満 | ○ |  |  |  |  |
|  | 上限超過 |  | ○ |  |  |  |
|  | 小数 |  |  | ○ |  |  |
|  | 空欄 |  |  |  | ○ |  |

**選定理由**　範囲の両端から一つ外れた値、範囲内の小数、未入力を使い、暗黙の補正や既定値への置換を検出する。

#### 項目表

**共通の期待値**　一覧の結果（追加順）　未処理 ／ 新規保存数　0件 ／ 保存形式と寸法（px）　なし ／ 左側の画素　なし

| No. | 入力・条件 | 期待値 | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- |
|  | 品質 | 設定エラーの箇所 | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E3-12 <TC_Q_LOW>` | 0 | 品質 | <a id="ER_Q_LOW"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-13 <TC_Q_HIGH>` | 101 | 品質 | <a id="ER_Q_HIGH"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-14 <TC_Q_FRAC>` | 9.5 | 品質 | <a id="ER_Q_FRAC"></a>合格 | — | 4f9be6bf5306 |
| {need}`E3-15 <TC_Q_BLANK>` | 空 | 品質 | <a id="ER_Q_BLANK"></a>合格 | — | 4f9be6bf5306 |

## E4　失敗時の処理（外部テスト）

### 上書きの防止

**テスト目的**　出力パスが衝突しても先に存在した内容を保つ。

**テスト内容**　保存予定のパスを重ね、結果の順序と保存された内容を照合する。

#### 観点表

| 観点 | 値 | E4-01 | E4-02 | E4-03 | 補足 |
| --- | --- | --- | --- | --- | --- |
| 競合相手 | 既存の別ファイル | ○ |  |  |  |
|  | 原本 |  | ○ |  |  |
|  | 直前の変換結果 |  |  | ○ |  |

**選定理由**　原本の破壊、既存ファイルの置換と同一バッチ内の後勝ちを識別するため、異なる内容を持つ同名ファイルを用意する。

#### 項目表

**共通の条件**　出力形式　PNG

**共通の期待値**　設定エラーの箇所　なし

| No. | 入力・条件 | 期待値 |  |  |  | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 試料 | 一覧の結果（追加順） | 新規保存数 | 保存形式と寸法（px） | 左側の画素 | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E4-01 <TC_EXISTS>` | 既存 | 競合 | 0件 | なし | なし | <a id="ER_EXISTS"></a>合格 | — | 4f9be6bf5306 |
| {need}`E4-02 <TC_SELF>` | 原本 | 競合 | 0件 | なし | なし | <a id="ER_SELF"></a>合格 | — | 4f9be6bf5306 |
| {need}`E4-03 <TC_COLLIDE>` | 同名 | 成功、競合 | 1件 | PNG 80x40 | 透過 | <a id="ER_COLLIDE"></a>合格 | — | 4f9be6bf5306 |

### 失敗理由の識別

**テスト目的**　読込時の異常と変換後の寸法超過を区別する。

**テスト内容**　変換できない画像を一つずつ処理し、一覧の理由と出力の有無を照合する。

#### 観点表

| 観点 | 値 | E4-04 | E4-05 | E4-06 | 補足 |
| --- | --- | --- | --- | --- | --- |
| 原因 | 破損 | ○ |  |  |  |
|  | 対応外形式 |  | ○ |  |  |
|  | 出力上限超過 |  |  | ○ |  |

**選定理由**　拡張子が同じ試料で実形式と読み込み可否を切り分け、正常な入力に対する過大な出力指定と区別する。

#### 項目表

**共通の条件**　{ref}`共通設定 <report-5185fa2d649a-common>`

**共通の期待値**　設定エラーの箇所　なし ／ 新規保存数　0件 ／ 保存形式と寸法（px）　なし ／ 左側の画素　なし

| No. | 入力・条件 |  |  | 期待値 | 実行結果 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | 試料 | リサイズ方法 | 指定値 | 一覧の結果（追加順） | 結果 | 対象外の理由 | テスト対象 Ver |
| {need}`E4-04 <TC_BROKEN>` | 破損 | — | — | 破損 | <a id="ER_BROKEN"></a>合格 | — | 4f9be6bf5306 |
| {need}`E4-05 <TC_UNSUPPORTED>` | 非対応 | — | — | 非対応 | <a id="ER_UNSUPPORTED"></a>合格 | — | 4f9be6bf5306 |
| {need}`E4-06 <TC_TOO_LARGE>` | 上限 | 幅 | 20000 | 上限 | <a id="ER_TOO_LARGE"></a>合格 | — | 4f9be6bf5306 |

## 関連文書

- {doc}`テスト報告書の一覧 <report>`
- {doc}`テスト仕様書（現行版） <index>`

```{unit_result} 合格
:id: UR_MIN
:records: TC_MIN
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{unit_result} 合格
:id: UR_DOWN
:records: TC_DOWN
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{unit_result} 合格
:id: UR_HALF
:records: TC_HALF
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{unit_result} 合格
:id: UR_UP
:records: TC_UP
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{unit_result} 合格
:id: UR_EDGE_MAX
:records: TC_EDGE_MAX
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{unit_result} 合格
:id: UR_EDGE_OVER
:records: TC_EDGE_OVER
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{unit_result} 合格
:id: UR_AREA_MAX
:records: TC_AREA_MAX
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{unit_result} 合格
:id: UR_AREA_OVER
:records: TC_AREA_OVER
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_FILES
:records: TC_FILES
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_FOLDER
:records: TC_FOLDER
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_UNIQUE
:records: TC_UNIQUE
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_CLEAR
:records: TC_CLEAR
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_JPEG_JPEG
:records: TC_JPEG_JPEG
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_JPEG_PNG
:records: TC_JPEG_PNG
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_JPEG_WEBP
:records: TC_JPEG_WEBP
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_PNG_JPEG
:records: TC_PNG_JPEG
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_PNG_PNG
:records: TC_PNG_PNG
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_PNG_WEBP
:records: TC_PNG_WEBP
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_WEBP_JPEG
:records: TC_WEBP_JPEG
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_WEBP_PNG
:records: TC_WEBP_PNG
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_WEBP_WEBP
:records: TC_WEBP_WEBP
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_KEEP
:records: TC_KEEP
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_WIDTH
:records: TC_WIDTH
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_HEIGHT
:records: TC_HEIGHT
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_SCALE
:records: TC_SCALE
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_PLAIN
:records: TC_PLAIN
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_ROTATE
:records: TC_ROTATE
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_JPEG1
:records: TC_Q_JPEG1
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_JPEG100
:records: TC_Q_JPEG100
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_PNG1
:records: TC_Q_PNG1
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_PNG100
:records: TC_Q_PNG100
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_WEBP1
:records: TC_Q_WEBP1
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_WEBP100
:records: TC_Q_WEBP100
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_EMPTY
:records: TC_EMPTY
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_DEST
:records: TC_DEST
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_W_BLANK
:records: TC_W_BLANK
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_W_ZERO
:records: TC_W_ZERO
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_W_DEC
:records: TC_W_DEC
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_H_BLANK
:records: TC_H_BLANK
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_H_ZERO
:records: TC_H_ZERO
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_H_DEC
:records: TC_H_DEC
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_S_BLANK
:records: TC_S_BLANK
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_S_ZERO
:records: TC_S_ZERO
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_S_DEC
:records: TC_S_DEC
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_LOW
:records: TC_Q_LOW
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_HIGH
:records: TC_Q_HIGH
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_FRAC
:records: TC_Q_FRAC
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_Q_BLANK
:records: TC_Q_BLANK
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_EXISTS
:records: TC_EXISTS
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_SELF
:records: TC_SELF
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_COLLIDE
:records: TC_COLLIDE
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_BROKEN
:records: TC_BROKEN
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_UNSUPPORTED
:records: TC_UNSUPPORTED
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

```{external_result} 合格
:id: ER_TOO_LARGE
:records: TC_TOO_LARGE
:verdict: passed
:spec_rev: 5185fa2d649a
:tool_ver: 4f9be6bf5306
:hide:
```

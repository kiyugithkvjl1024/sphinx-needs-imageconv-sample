---
orphan: true
---

# 画像一括変換ツールの設計書

## 入力の管理

```{design} 選択順を保つパス辞書
:id: DS_QUEUE
:designs: SP_FILES, SP_FOLDER, SP_UNIQUE, SP_CLEAR
:design_test: optional
:test_reason: 追加・消去後の行と出力数を観測できる。

ファイル選択の戻り値、または直下のファイルを大文字小文字を区別しない名前順に並べて登録する。実パスを OS に合わせて正規化したキーを一覧の行 ID と兼用する。
```

## 実行前の検査

```{design} 設定を確定してから処理を開始
:id: DS_CHECK
:designs: SP_EMPTY, SP_DEST, SP_AMOUNT, SP_RANGE
:design_test: optional
:test_reason: 通知、未実行行と空の保存先を照合できる。

対象、既存フォルダ、品質、リサイズ値の順で検査する。前後の空白を除き、十進数字から正の整数を得る。指定なしではリサイズ値を使わない。
```

## 出力寸法

```{design} 整数比の丸めと上限判定
:id: DS_SIZE
:designs: SP_KEEP, SP_WIDTH, SP_HEIGHT, SP_SCALE, SP_LIMIT
:design_test: required
:test_reason: 巨大な画像を確保せずに、長辺と面積の上限および端数の処理を個別に判定する。

分子を n、分母を d として (2n + d) を 2d で割った整数商と 1 の大きい方を採用する。倍率では各辺の元の長さを使う。変換後の長辺と面積を検査してから画素を拡縮する。
```

## 入力画像

```{design} 実形式の選別と向き補正
:id: DS_DECODE
:designs: SP_READ, SP_ORIENT, SP_BROKEN, SP_UNSUPPORTED
:design_test: optional
:test_reason: 偽装拡張子、壊れたデータ、回転画像の結果が異なる。

Pillow が識別した形式を許可リストと照合し、先頭フレームに EXIF 転置を適用する。識別不能・デコード失敗と、識別済みの対象外形式を別の状態で返す。
```

## 出力画像

```{design} 透明度と形式ごとの符号化
:id: DS_ENCODE
:designs: SP_JPEG, SP_PNG, SP_WEBP, SP_QUALITY
:design_test: optional
:test_reason: 再読込した画像を、指定品質で独立に符号化した試料または PNG の画素と比較できる。

透明情報があれば RGBA、なければ RGB に変換し、寸法が変わる場合は Lanczos で補間する。JPEG のみ白地に合成する。付帯情報を除き、JPEG と WebP にだけ品質を渡す。
```

## ファイルの保護

```{design} 排他作成による保存
:id: DS_WRITE
:designs: SP_EXISTS, SP_COLLIDE
:design_test: optional
:test_reason: 原本・既存ファイルと、同名の先行結果の内容を処理前後で照合できる。

基底名に出力形式の拡張子を付け、バイナリの排他作成で開く。既存なら競合とする。書き込み失敗時は作成時と同じファイルであることを照合してから削除を試みる。
```

## 結果の反映

```{design} 変換と一覧更新を分離
:id: DS_RUN
:designs: SP_CONTINUE, SP_ROWS
:design_test: optional
:test_reason: 混在バッチで一覧の順序と後続の保存を確認できる。

開始時に入力と設定を固定し、変換中の再実行を抑止する。別スレッドで順に処理し、個別の結果をキュー経由で Tk のイベントループへ返す。終了通知で操作を再開する。
```

## 関連文書

- {doc}`仕様書 <spec>`
- {doc}`テスト仕様書 <index>`

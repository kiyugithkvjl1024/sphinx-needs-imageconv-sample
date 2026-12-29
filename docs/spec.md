---
orphan: true
---

# 画像一括変換ツールの仕様書

## 対象の収集

```{spec} 複数選択したファイルを一覧に追加する
:id: SP_FILES
:specifies: REQ_PICK

選択ダイアログが返した順に末尾へ追加する。
```

```{spec} フォルダ直下のファイルを名前順に追加する
:id: SP_FOLDER
:specifies: REQ_PICK

拡張子による除外は行わず、子フォルダには入らない。
```

```{spec} 同じパスを再度追加しても行を増やさない
:id: SP_UNIQUE
:specifies: REQ_PICK
```

```{spec} クリアで対象をすべて取り除く
:id: SP_CLEAR
:specifies: REQ_PICK
```

## 保存形式

出力名は入力名の最後の拡張子を置き換え、選択した既存フォルダに保存する。

```{spec} 画像の実形式で入力可否を決める
:id: SP_READ
:specifies: REQ_FORMAT

JPEG、PNG、WebP の静止画を扱う。
```

```{spec} JPEG は透明部分を白で合成し .jpg に保存する
:id: SP_JPEG
:specifies: REQ_FORMAT
```

```{spec} PNG は透明度を保ち .png に保存する
:id: SP_PNG
:specifies: REQ_FORMAT
```

```{spec} WebP は透明度を保ち .webp に保存する
:id: SP_WEBP
:specifies: REQ_FORMAT
```

```{spec} JPEG と WebP に指定品質を適用する
:id: SP_QUALITY
:specifies: REQ_FORMAT

PNG では品質にかかわらず同じ画素を保存する。
```

```{spec} EXIF の向きに従ってから寸法を決める
:id: SP_ORIENT
:specifies: REQ_FORMAT
```

## 寸法

計算した辺は 0.5 以上を切り上げる四捨五入で整数化し、最小値を 1 px とする。

```{spec} 指定なしでは元の寸法を保つ
:id: SP_KEEP
:specifies: REQ_SIZE
```

```{spec} 幅を指定したときは高さを比例計算する
:id: SP_WIDTH
:specifies: REQ_SIZE
```

```{spec} 高さを指定したときは幅を比例計算する
:id: SP_HEIGHT
:specifies: REQ_SIZE
```

```{spec} 倍率を百分率として両辺に掛ける
:id: SP_SCALE
:specifies: REQ_SIZE
```

```{spec} 出力の一辺が 16,384 px または総画素数が 4,000 万を超えた画像は保存しない
:id: SP_LIMIT
:specifies: REQ_SIZE

超過した行に上限エラーを表示する。
```

## 開始条件

条件を満たさないときは該当箇所を通知し、変換を開始しない。

```{spec} 対象が空なら入力の追加を求める
:id: SP_EMPTY
:specifies: REQ_CHECK
```

```{spec} 出力フォルダが未指定なら保存先の指定を求める
:id: SP_DEST
:specifies: REQ_CHECK
```

```{spec} 幅・高さ・倍率には正の整数を求める
:id: SP_AMOUNT
:specifies: REQ_CHECK
```

```{spec} 品質には 1〜100 の整数を求める
:id: SP_RANGE
:specifies: REQ_CHECK
```

## 一括処理

```{spec} 出力先が既に存在するときは上書きせず競合を表示する
:id: SP_EXISTS
:specifies: REQ_BATCH

原本と出力先が一致する場合も同じ扱いである。
```

```{spec} 同一バッチの同名出力は最初の成功分を残す
:id: SP_COLLIDE
:specifies: REQ_BATCH

後続の行は競合とする。
```

```{spec} 読み込めない画像を破損として表示する
:id: SP_BROKEN
:specifies: REQ_BATCH
```

```{spec} 対応外の実形式を破損と区別して表示する
:id: SP_UNSUPPORTED
:specifies: REQ_BATCH
```

```{spec} 個別の失敗後も後続の画像を処理する
:id: SP_CONTINUE
:specifies: REQ_BATCH
```

```{spec} 入力ごとに元のパスと結果を同じ行に表示する
:id: SP_ROWS
:specifies: REQ_BATCH

成功時には出力パスを併記する。
```

## 関連文書

- {doc}`要求仕様書 <requirements>`
- {doc}`テスト仕様書 <index>`

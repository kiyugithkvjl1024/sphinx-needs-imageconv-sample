# E2　画像変換（外部テスト）

```{external_spec} 画像変換
:id: TS_CONVERT
:targets: REQ_FORMAT, REQ_SIZE, REQ_CHECK
```

## 形式と透明度

```{test_view} 形式と透明度
:id: TV_FORMAT
:in_spec: TS_CONVERT
:purpose: 形式の組み合わせごとに、透明部分が白地または透過として保存される。
:points: 元の形式=JPEG|PNG|WebP; 出力形式=JPEG|PNG|WebP
:reason: 不透明な写真と透過を持つ二形式を使う。同形式への保存も含め、読込経路に依存する透明度の消失や白合成の漏れを検出する。

変換後の実形式、寸法と画素を読み戻し、拡張子と照合する。
```

## 縦横比の維持

```{test_view} 縦横比の維持
:id: TV_RESIZE
:in_spec: TS_CONVERT
:purpose: 指定した辺と倍率が出力の両辺に反映される。
:points: リサイズ方法=指定なし|幅|高さ|倍率
:reason: 幅と高さに同じ数値を与え、参照する辺の逆転を見分ける。倍率は 100 % を超える値で拡大も確認する。

横長の透過画像を変換し、寸法と左右の画素を比較する。
```

## 向きの補正

```{test_view} 向きの補正
:id: TV_ROTATE
:in_spec: TS_CONVERT
:purpose: 表示上の縦横に従って寸法が決まる。
:points: 向き情報=なし|右に90度
:reason: 同じ格納寸法で向きだけを変え、転置を省いた処理を検出する。

JPEG を PNG に保存し、出力の縦横と画素配置を照合する。
```

## 品質の両端

```{test_view} 品質の両端
:id: TV_QUALITY
:in_spec: TS_CONVERT
:purpose: 品質の下限と上限を許容し、形式に応じて反映する。
:points: 出力形式=JPEG|PNG|WebP; 品質の位置=下限|上限
:reason: 異なる品質で画素差が出る模様を選び、既定値への固定や、可逆な PNG に対する意図しない画質変更を検出する。

JPEG 試料を保存して復号し、指定品質で別に符号化した画像、または PNG の場合は元の画素と比較する。
```

## 関連文書

- {doc}`要求仕様書 <../requirements>`
- {doc}`仕様書 <../spec>`
- {doc}`テスト仕様書 <../index>`

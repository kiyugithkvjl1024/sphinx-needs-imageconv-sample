# E1　入力一覧（外部テスト）

```{external_spec} 入力一覧
:id: TS_PICK
:targets: REQ_PICK, REQ_CHECK, REQ_BATCH
```

## 選択と消去

```{test_view} 選択と消去
:id: TV_ADD
:in_spec: TS_PICK
:purpose: 選択の重なりや消去がそのまま変換件数に反映される。
:points: 一覧の作り方=複数ファイル|フォルダのみ|ファイルとフォルダの重複|追加後に消去
:reason: 同時選択とフォルダ走査の違い、重複した行の二重処理、消去した対象の残留を見分ける。

追加方法を変えて変換し、元のパスの順序、各行の状態と新規保存数を確認する。
```

## 関連文書

- {doc}`要求仕様書 <../requirements>`
- {doc}`仕様書 <../spec>`
- {doc}`テスト仕様書 <../index>`

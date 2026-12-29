---
orphan: true
---

# 画像一括変換ツールの実装対応表

## 入力の管理

```{impl} 選択順を保つパス辞書
:id: IMP_QUEUE
:implements: DS_QUEUE

{download}`tool/gui.py <../tool/gui.py>` の `ImageConverterApp._pick_files、_pick_folder、_add、_clear`
```

## 実行前の検査

```{impl} 設定を確定してから処理を開始
:id: IMP_CHECK
:implements: DS_CHECK

{download}`tool/gui.py <../tool/gui.py>` の `ImageConverterApp._settings、_positive_integer`
```

## 出力寸法

```{impl} 整数比の丸めと上限判定
:id: IMP_SIZE
:implements: DS_SIZE

{download}`tool/engine.py <../tool/engine.py>` の `resized_size、_round_dimension`
```

## 入力画像

```{impl} 実形式の選別と向き補正
:id: IMP_DECODE
:implements: DS_DECODE

{download}`tool/engine.py <../tool/engine.py>` の `_load`
```

## 出力画像

```{impl} 透明度と形式ごとの符号化
:id: IMP_ENCODE
:implements: DS_ENCODE

{download}`tool/engine.py <../tool/engine.py>` の `_load、_save、FORMATS`
```

## ファイルの保護

```{impl} 排他作成による保存
:id: IMP_WRITE
:implements: DS_WRITE

{download}`tool/engine.py <../tool/engine.py>` の `convert_image、_save`
```

## 結果の反映

```{impl} 変換と一覧更新を分離
:id: IMP_RUN
:implements: DS_RUN

{download}`tool/gui.py <../tool/gui.py>` の `ImageConverterApp._start、_run、_poll`
```

## 関連文書

- {doc}`設計書 <design>`
- {doc}`テスト仕様書 <index>`

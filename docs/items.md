# 画像一括変換ツールのテスト項目

## U1　寸法計算

```{test} 高さの端数が最小値未満
:id: TC_MIN
:case_no: U1-01
:covers: TV_ROUND
:verifies: DS_SIZE
:marks: 丸め位置=最小値未満
:source_size: 10x1
:mode: 幅
:amount: 1
:exp_size: 1x1
```

```{test} 高さの端数が半分未満
:id: TC_DOWN
:case_no: U1-02
:covers: TV_ROUND
:verifies: DS_SIZE
:marks: 丸め位置=半分未満
:source_size: 10x24
:mode: 幅
:amount: 1
:exp_size: 1x2
```

```{test} 高さの端数がちょうど半分
:id: TC_HALF
:case_no: U1-03
:covers: TV_ROUND
:verifies: DS_SIZE
:marks: 丸め位置=ちょうど半分
:source_size: 10x25
:mode: 幅
:amount: 1
:exp_size: 1x3
```

```{test} 高さの端数が半分超
:id: TC_UP
:case_no: U1-04
:covers: TV_ROUND
:verifies: DS_SIZE
:marks: 丸め位置=半分超
:source_size: 10x26
:mode: 幅
:amount: 1
:exp_size: 1x3
```

```{test} 長辺の上限一致
:id: TC_EDGE_MAX
:case_no: U1-05
:covers: TV_LIMIT
:verifies: DS_SIZE
:marks: 制限の種類=長辺; 境界位置=上限一致
:source_size: 16384x1
:mode: 指定なし
:amount: 空
:exp_size: 16384x1
```

```{test} 長辺の直上
:id: TC_EDGE_OVER
:case_no: U1-06
:covers: TV_LIMIT
:verifies: DS_SIZE
:marks: 制限の種類=長辺; 境界位置=直上
:source_size: 16385x1
:mode: 指定なし
:amount: 空
:exp_size: 上限超過
```

```{test} 面積の上限一致
:id: TC_AREA_MAX
:case_no: U1-07
:covers: TV_LIMIT
:verifies: DS_SIZE
:marks: 制限の種類=面積; 境界位置=上限一致
:source_size: 8000x5000
:mode: 指定なし
:amount: 空
:exp_size: 8000x5000
```

```{test} 面積の直上
:id: TC_AREA_OVER
:case_no: U1-08
:covers: TV_LIMIT
:verifies: DS_SIZE
:marks: 制限の種類=面積; 境界位置=直上
:source_size: 8000x5001
:mode: 指定なし
:amount: 空
:exp_size: 上限超過
```

## E1　入力一覧

```{test} 複数ファイル
:id: TC_FILES
:case_no: E1-01
:covers: TV_ADD
:verifies: REQ_PICK, SP_FILES, SP_ROWS
:marks: 一覧の作り方=複数ファイル
:fixture: 複数
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功、成功
:exp_files: 2
:exp_image: JPEG 80x40、JPEG 80x40
:exp_alpha: 白、白
```

```{test} フォルダのみ
:id: TC_FOLDER
:case_no: E1-02
:covers: TV_ADD
:verifies: SP_FOLDER, SP_CONTINUE, SP_ROWS
:marks: 一覧の作り方=フォルダのみ
:fixture: 混在
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 破損、非対応、成功
:exp_files: 1
:exp_image: JPEG 80x40
:exp_alpha: 白
```

```{test} ファイルとフォルダの重複
:id: TC_UNIQUE
:case_no: E1-03
:covers: TV_ADD
:verifies: SP_UNIQUE
:marks: 一覧の作り方=ファイルとフォルダの重複
:fixture: 重複
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: JPEG 80x40
:exp_alpha: 白
```

```{test} 追加後に消去
:id: TC_CLEAR
:case_no: E1-04
:covers: TV_ADD
:verifies: SP_CLEAR, SP_EMPTY
:marks: 一覧の作り方=追加後に消去
:fixture: クリア
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: 入力
:exp_rows: なし
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

## E2　画像変換

```{test} JPEG から JPEG
:id: TC_JPEG_JPEG
:case_no: E2-01
:covers: TV_FORMAT
:verifies: SP_READ, SP_JPEG
:marks: 元の形式=JPEG
:fixture: JPEG
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: JPEG 80x40
:exp_alpha: 不透明
```

```{test} JPEG から PNG
:id: TC_JPEG_PNG
:case_no: E2-02
:covers: TV_FORMAT
:verifies: SP_READ, SP_PNG
:marks: 元の形式=JPEG
:fixture: JPEG
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 80x40
:exp_alpha: 不透明
```

```{test} JPEG から WebP
:id: TC_JPEG_WEBP
:case_no: E2-03
:covers: TV_FORMAT
:verifies: SP_READ, SP_WEBP
:marks: 元の形式=JPEG
:fixture: JPEG
:fmt: WebP
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: WebP 80x40
:exp_alpha: 不透明
```

```{test} PNG から JPEG
:id: TC_PNG_JPEG
:case_no: E2-04
:covers: TV_FORMAT
:verifies: REQ_FORMAT, SP_READ, SP_JPEG
:marks: 元の形式=PNG
:fixture: PNG
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: JPEG 80x40
:exp_alpha: 白
```

```{test} PNG から PNG
:id: TC_PNG_PNG
:case_no: E2-05
:covers: TV_FORMAT
:verifies: SP_READ, SP_PNG
:marks: 元の形式=PNG
:fixture: PNG
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 80x40
:exp_alpha: 透過
```

```{test} PNG から WebP
:id: TC_PNG_WEBP
:case_no: E2-06
:covers: TV_FORMAT
:verifies: SP_READ, SP_WEBP
:marks: 元の形式=PNG
:fixture: PNG
:fmt: WebP
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: WebP 80x40
:exp_alpha: 透過
```

```{test} WebP から JPEG
:id: TC_WEBP_JPEG
:case_no: E2-07
:covers: TV_FORMAT
:verifies: SP_READ, SP_JPEG
:marks: 元の形式=WebP
:fixture: WebP
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: JPEG 80x40
:exp_alpha: 白
```

```{test} WebP から PNG
:id: TC_WEBP_PNG
:case_no: E2-08
:covers: TV_FORMAT
:verifies: SP_READ, SP_PNG
:marks: 元の形式=WebP
:fixture: WebP
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 80x40
:exp_alpha: 透過
```

```{test} WebP から WebP
:id: TC_WEBP_WEBP
:case_no: E2-09
:covers: TV_FORMAT
:verifies: SP_READ, SP_WEBP
:marks: 元の形式=WebP
:fixture: WebP
:fmt: WebP
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: WebP 80x40
:exp_alpha: 透過
```

```{test} 指定なしで変換
:id: TC_KEEP
:case_no: E2-10
:covers: TV_RESIZE
:verifies: SP_KEEP
:fixture: PNG
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 80x40
:exp_alpha: 透過
```

```{test} 幅で変換
:id: TC_WIDTH
:case_no: E2-11
:covers: TV_RESIZE
:verifies: REQ_SIZE, SP_WIDTH
:fixture: PNG
:fmt: PNG
:mode: 幅
:amount: 30
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 30x15
:exp_alpha: 透過
```

```{test} 高さで変換
:id: TC_HEIGHT
:case_no: E2-12
:covers: TV_RESIZE
:verifies: SP_HEIGHT
:fixture: PNG
:fmt: PNG
:mode: 高さ
:amount: 30
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 60x30
:exp_alpha: 透過
```

```{test} 倍率で変換
:id: TC_SCALE
:case_no: E2-13
:covers: TV_RESIZE
:verifies: SP_SCALE
:fixture: PNG
:fmt: PNG
:mode: 倍率
:amount: 125
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 100x50
:exp_alpha: 透過
```

```{test} 向き情報がなし
:id: TC_PLAIN
:case_no: E2-14
:covers: TV_ROTATE
:verifies: SP_ORIENT
:marks: 向き情報=なし
:fixture: JPEG
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 80x40
:exp_alpha: 不透明
```

```{test} 向き情報が右に90度
:id: TC_ROTATE
:case_no: E2-15
:covers: TV_ROTATE
:verifies: SP_ORIENT
:marks: 向き情報=右に90度
:fixture: 回転
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 40x80
:exp_alpha: 不透明
```

```{test} JPEG の品質下限
:id: TC_Q_JPEG1
:case_no: E2-16
:covers: TV_QUALITY
:verifies: SP_QUALITY, SP_RANGE
:marks: 品質の位置=下限
:fixture: JPEG
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 1
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: JPEG 80x40
:exp_alpha: 不透明
```

```{test} JPEG の品質上限
:id: TC_Q_JPEG100
:case_no: E2-17
:covers: TV_QUALITY
:verifies: SP_QUALITY, SP_RANGE
:marks: 品質の位置=上限
:fixture: JPEG
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 100
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: JPEG 80x40
:exp_alpha: 不透明
```

```{test} PNG の品質下限
:id: TC_Q_PNG1
:case_no: E2-18
:covers: TV_QUALITY
:verifies: SP_QUALITY, SP_RANGE
:marks: 品質の位置=下限
:fixture: JPEG
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 1
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 80x40
:exp_alpha: 不透明
```

```{test} PNG の品質上限
:id: TC_Q_PNG100
:case_no: E2-19
:covers: TV_QUALITY
:verifies: SP_QUALITY, SP_RANGE
:marks: 品質の位置=上限
:fixture: JPEG
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 100
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: PNG 80x40
:exp_alpha: 不透明
```

```{test} WebP の品質下限
:id: TC_Q_WEBP1
:case_no: E2-20
:covers: TV_QUALITY
:verifies: SP_QUALITY, SP_RANGE
:marks: 品質の位置=下限
:fixture: JPEG
:fmt: WebP
:mode: 指定なし
:amount: 空
:quality: 1
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: WebP 80x40
:exp_alpha: 不透明
```

```{test} WebP の品質上限
:id: TC_Q_WEBP100
:case_no: E2-21
:covers: TV_QUALITY
:verifies: SP_QUALITY, SP_RANGE
:marks: 品質の位置=上限
:fixture: JPEG
:fmt: WebP
:mode: 指定なし
:amount: 空
:quality: 100
:exp_error: なし
:exp_rows: 成功
:exp_files: 1
:exp_image: WebP 80x40
:exp_alpha: 不透明
```

## E3　開始前の検査

```{test} 対象を追加しない
:id: TC_EMPTY
:case_no: E3-01
:covers: TV_MISSING
:verifies: REQ_CHECK, SP_EMPTY
:marks: 不足箇所=入力
:fixture: 空
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: 入力
:exp_rows: なし
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 保存先を選ばない
:id: TC_DEST
:case_no: E3-02
:covers: TV_MISSING
:verifies: SP_DEST
:marks: 不足箇所=保存先
:fixture: 保存先なし
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: 保存先
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 幅に空欄を指定
:id: TC_W_BLANK
:case_no: E3-03
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=空欄
:fixture: PNG
:fmt: JPEG
:mode: 幅
:amount: 空
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 幅にゼロを指定
:id: TC_W_ZERO
:case_no: E3-04
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=ゼロ
:fixture: PNG
:fmt: JPEG
:mode: 幅
:amount: 0
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 幅に小数を指定
:id: TC_W_DEC
:case_no: E3-05
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=小数
:fixture: PNG
:fmt: JPEG
:mode: 幅
:amount: 1.5
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 高さに空欄を指定
:id: TC_H_BLANK
:case_no: E3-06
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=空欄
:fixture: PNG
:fmt: JPEG
:mode: 高さ
:amount: 空
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 高さにゼロを指定
:id: TC_H_ZERO
:case_no: E3-07
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=ゼロ
:fixture: PNG
:fmt: JPEG
:mode: 高さ
:amount: 0
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 高さに小数を指定
:id: TC_H_DEC
:case_no: E3-08
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=小数
:fixture: PNG
:fmt: JPEG
:mode: 高さ
:amount: 1.5
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 倍率に空欄を指定
:id: TC_S_BLANK
:case_no: E3-09
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=空欄
:fixture: PNG
:fmt: JPEG
:mode: 倍率
:amount: 空
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 倍率にゼロを指定
:id: TC_S_ZERO
:case_no: E3-10
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=ゼロ
:fixture: PNG
:fmt: JPEG
:mode: 倍率
:amount: 0
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 倍率に小数を指定
:id: TC_S_DEC
:case_no: E3-11
:covers: TV_BAD_SIZE
:verifies: SP_AMOUNT
:marks: 入力の不備=小数
:fixture: PNG
:fmt: JPEG
:mode: 倍率
:amount: 1.5
:quality: 90
:exp_error: サイズ
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 品質が下限未満
:id: TC_Q_LOW
:case_no: E3-12
:covers: TV_BAD_QUALITY
:verifies: SP_RANGE
:marks: 不正な品質=下限未満
:fixture: PNG
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 0
:exp_error: 品質
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 品質が上限超過
:id: TC_Q_HIGH
:case_no: E3-13
:covers: TV_BAD_QUALITY
:verifies: SP_RANGE
:marks: 不正な品質=上限超過
:fixture: PNG
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 101
:exp_error: 品質
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 品質が小数
:id: TC_Q_FRAC
:case_no: E3-14
:covers: TV_BAD_QUALITY
:verifies: SP_RANGE
:marks: 不正な品質=小数
:fixture: PNG
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 9.5
:exp_error: 品質
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 品質が空欄
:id: TC_Q_BLANK
:case_no: E3-15
:covers: TV_BAD_QUALITY
:verifies: SP_RANGE
:marks: 不正な品質=空欄
:fixture: PNG
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 空
:exp_error: 品質
:exp_rows: 未処理
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

## E4　失敗時の処理

```{test} 既存の別ファイルと同名
:id: TC_EXISTS
:case_no: E4-01
:covers: TV_CONFLICT
:verifies: SP_EXISTS
:marks: 競合相手=既存の別ファイル
:fixture: 既存
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 競合
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 原本と同名
:id: TC_SELF
:case_no: E4-02
:covers: TV_CONFLICT
:verifies: SP_EXISTS
:marks: 競合相手=原本
:fixture: 原本
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 競合
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 直前の変換結果と同名
:id: TC_COLLIDE
:case_no: E4-03
:covers: TV_CONFLICT
:verifies: REQ_BATCH, SP_COLLIDE, SP_ROWS
:marks: 競合相手=直前の変換結果
:fixture: 同名
:fmt: PNG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 成功、競合
:exp_files: 1
:exp_image: PNG 80x40
:exp_alpha: 透過
```

```{test} 途中で切れた PNG
:id: TC_BROKEN
:case_no: E4-04
:covers: TV_FAIL
:verifies: SP_BROKEN
:marks: 原因=破損
:fixture: 破損
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 破損
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 拡張子が .png の BMP
:id: TC_UNSUPPORTED
:case_no: E4-05
:covers: TV_FAIL
:verifies: SP_UNSUPPORTED
:marks: 原因=対応外形式
:fixture: 非対応
:fmt: JPEG
:mode: 指定なし
:amount: 空
:quality: 90
:exp_error: なし
:exp_rows: 非対応
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

```{test} 上限を超える幅
:id: TC_TOO_LARGE
:case_no: E4-06
:covers: TV_FAIL
:verifies: SP_LIMIT
:marks: 原因=出力上限超過
:fixture: 上限
:fmt: JPEG
:mode: 幅
:amount: 20000
:quality: 90
:exp_error: なし
:exp_rows: 上限
:exp_files: 0
:exp_image: なし
:exp_alpha: なし
```

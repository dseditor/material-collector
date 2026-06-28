# 歸檔:目錄與檔名模板

決定「圖抓下來怎麼擺」。模板用 Python format 字串,欄位來自各平台 metadata(用 `-K` 查)。

## 兩種放法

### A. 固定資料夾 `-D`(本 skill 預設,適合按主題)
`-D "路徑"` 把所有圖**平鋪**進指定資料夾,**忽略**目錄模板。跨平台同主題壓一起做情緒板最方便。
```
gallery-dl -D "F:/materials/極簡室內" --filename "{category}_{id}.{extension}" "<URL>"
```
結果:
```
F:/materials/極簡室內/
  unsplash_abc123.jpg
  pinterest_998877.jpg
  behance_5566.png
```
檔名前綴 `{category}` 保留出處,不同平台 id 不撞名。

### B. 模板分層 `-d` + `--directory`(適合按平台/搜尋詞)
`-d` 設根目錄,`--directory` 用模板決定子層:
```
gallery-dl -d "F:/materials" --directory "{category}/{search_tags}" "<URL>"
```
> `--directory` 也可在 config.json 內按平台分別設定(見 `config.md`),比命令列更彈性。

## 常用欄位(因平台而異,先用 -K 確認)

| 欄位 | 說明 |
|---|---|
| `{category}` | extractor / 平台名(unsplash、pinterest...) |
| `{subcategory}` | 子類型(search、board、user...) |
| `{id}` | 作品/圖片 ID |
| `{filename}` | 原始檔名(不含副檔名) |
| `{extension}` | 副檔名 |
| `{date}` | 上傳日期(可格式化:`{date:%Y-%m}`) |
| `{search_tags}` | 搜尋關鍵字(搜尋頁才有) |
| `{user[name]}` 或 `{author}` | 作者(巢狀欄位用 `[]`) |

模板可加格式:`{date:%Y%m%d}`、字串截斷 `{title:.50}`、預設值 `{title:?/_/}`(空值時的處理)。

## 四種歸檔方案(對應不同工作習慣)

### 1. 按主題/標籤(本 skill 預設 ★)
跨平台同主題集中,適合情緒板。
```
-D "F:/materials/{主題手動填}" --filename "{category}_{id}.{extension}"
```

### 2. 按平台 + 搜尋詞
來源清楚,適合長期素材庫。
```
-d "F:/materials" --directory "{category}/{search_tags}" --filename "{id}.{extension}"
```

### 3. 按專案
以案件為單位。
```
-D "F:/projects/客戶A提案/素材" --filename "{category}_{id}.{extension}"
```

### 4. 按用途/解析度(可印刷 vs 參考)
用 `--filter` 分兩次抓到不同資料夾:
```
# 高解→可印刷
gallery-dl -D "F:/materials/{主題}/print" --filter "width>=3000" "<URL>"
# 其餘→參考
gallery-dl -D "F:/materials/{主題}/ref"   --filter "width<3000"  "<URL>"
```

## 小技巧
- 檔名加日期方便排序:`--filename "{date:%Y%m%d}_{category}_{id}.{extension}"`
- 中文主題資料夾在 Windows 沒問題(NTFS 支援),但避免 `\ / : * ? " < > |` 等非法字元。
- 想保留作者結構又集中主題?用 `--directory "{主題}/{author}"`(需 `-d` 而非 `-D`)。

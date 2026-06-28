# 後處理與組織

抓完之後讓素材變得「可用」:去重、分類、做情緒板、產生索引。

## 1. 去重(內建,最重要)

用下載封存檔記錄抓過什麼,重跑自動跳過:
```
--download-archive "F:/materials/<主題>/.archive.sqlite3"
```
- 同主題共用一個封存檔 → 多次補抓不重複。
- 配 `-A 5`(連續 5 個已存在就中止)可做高效增量更新。
- 封存檔是 SQLite,刪掉它就會「忘記」抓過的東西、重新全抓。

## 2. gallery-dl 內建 postprocessors(寫在 config.json)

在 `extractor.postprocessors` 陣列加入:

### metadata —— 為每張圖存出處 sidecar(.json)
即使本 skill 預設不做授權過濾,留出處仍方便日後標註:
```json
{ "name": "metadata", "mode": "json", "extension": "json" }
```
每張圖旁產生 `<檔名>.json`,含來源網址、作者、標籤等。

### classify —— 依副檔名自動分到子資料夾
```json
{ "name": "classify",
  "mapping": { "圖片": ["jpg","jpeg","png","webp"], "動圖": ["gif","webm","mp4"] } }
```

### mtime —— 把檔案時間設成原始上傳日期(利於依時間排序)
```json
{ "name": "mtime" }
```

### exec —— 抓完跑外部指令(進階,慎用)
可在每張圖下載後呼叫工具(如壓縮、轉檔)。需要時再查官方文件。

> postprocessors 可針對某平台單獨設定(放在 `extractor.<平台>.postprocessors`)。

## 3. 做情緒板 / 縮圖牆

把主題資料夾的圖排成一張總覽圖:
```
python assets/scripts/make_contactsheet.py "F:/materials/<主題>"
```
- 產出 `<主題>_contactsheet.png`(可指定每列張數、縮圖大小)。
- 需要 Pillow:若未安裝,請使用者執行 `python -m pip install --user Pillow`。
- 參數說明見腳本檔頭註解。

## 4. 產生可瀏覽索引(免裝套件)

```
python assets/scripts/build_catalog.py "F:/materials/<主題>"
```
- 掃描資料夾(含 metadata sidecar 若有),產出 `catalog.html`,用瀏覽器開即可看縮圖牆 + 出處連結。
- 純標準函式庫,不需 Pillow。

## 建議的後處理順序

1. 抓取時就帶 `--download-archive`(去重)+ 視需要在 config 開 `metadata`(留出處)。
2. 抓完跑 `build_catalog.py` 快速瀏覽挑圖。
3. 確定要用的主題再跑 `make_contactsheet.py` 輸出情緒板交付/提案。
4. 不要的圖直接刪檔即可;封存檔仍記得抓過,除非你也清掉對應記錄(或乾脆重建)。

# 條件過濾(--filter)

這是 skill 的核心:把「我要什麼樣的圖」翻成 gallery-dl 看得懂的條件。

## 先探索:有哪些欄位可以篩?

不同平台的 metadata 欄位**不一樣**,動手寫 `--filter` 前先用 `-K` 看:
```
gallery-dl -K "<單張作品或一頁的URL>"
```
輸出會列出每個項目可用的 key(如 `width`、`height`、`extension`、`date`、`likes`、`tags`、`favorite_count`...)。**只能篩列出來的欄位**。

也可先模擬並印出某欄位確認值:
```
gallery-dl --simulate --range "1-3" -K "<URL>"
```

## --filter 語法

`--filter "<Python 表達式>"`,對每個項目求值,`True` 才下載。可用的內建:
- 比較:`==  !=  <  <=  >  >=`
- 邏輯:`and  or  not`
- 成員:`in`、`not in`
- 字串方法:`.lower()`、`.startswith()`、`.endswith()`
- `datetime(年,月,日)` 比較日期
- `len(...)`、`abs(...)`

> 多個 `--filter` 會以 AND 串接;影片/作品集層級的篩選用 `--chapter-filter`。

## 常用條件對照表

| 想要 | --filter 寫法 |
|---|---|
| 最小解析度(可印刷) | `"width>=3000 and height>=3000"` |
| Full HD 以上 | `"width>=1920 and height>=1080"` |
| 橫幅(landscape) | `"width>height"` |
| 直幅(portrait) | `"height>width"` |
| 接近正方形 | `"abs(width-height) < 100"` |
| 寬螢幕比例(約16:9) | `"width/height > 1.7 and width/height < 1.8"` |
| 只要特定格式 | `"extension in ('jpg','jpeg','png')"` |
| 排除 GIF/動圖 | `"extension not in ('gif','webm','mp4')"` |
| 2023 年以後 | `"date >= datetime(2023,1,1)"` |
| 高人氣(欄位名視平台) | `"likes>100"` 或 `"favorite_count>500"` |
| 標籤包含關鍵字 | `"'sunset' in tags"`(tags 為 list 時) |
| 標題含關鍵字 | `"'interior' in title.lower()"` |
| 多條件組合 | `"width>=1920 and width>height and extension=='jpg'"` |

## 數量與範圍控制(避免抓爆)

| 目的 | 參數 |
|---|---|
| 只抓第 1~60 項 | `--range "1-60"` |
| 抓第 10 項之後 | `--range "10-"` |
| 跳著抓(每3張取1) | `--range "1-60:3"` |
| 連續 N 個已存在就停止 | `-A 5`(`--abort 5`,搭配封存檔做增量更新很好用) |
| 作品集只取前幾章/頁 | `--chapter-range "1-3"` |

## 實戰範例

**「Pinterest 找 40 張橫幅、Full HD 以上的極簡室內」**
```
gallery-dl --simulate --range "1-40" \
  --filter "width>=1920 and width>height" \
  "https://www.pinterest.com/search/pins/?q=minimal%20interior"
```
(室內/設計風格用 Pinterest;Unsplash/Pexels 已被反爬牆擋,見 `sites.md`。)
先看數量對不對,再把 `--simulate` 拿掉並加上歸檔參數(見 SKILL.md 步驟 3)。

**「500px 某攝影師,只要超高解直幅作品」**
```
gallery-dl --filter "width>=4000 and height>width" "https://500px.com/p/<user>"
```

**「增量更新:每天補抓看板新圖,抓到舊的就停」**
```
gallery-dl --download-archive "F:/materials/<主題>/.archive.sqlite3" -A 5 "<看板URL>"
```

## 除錯
- 篩完一張都沒下載?→ 八成是欄位名猜錯或型別不符,回頭 `-K` 確認欄位真的存在、是數字還是字串。
- `tags` 有時是字串有時是 list,`in` 行為不同,用 `-K` 看實際型別。
- 表達式有引號衝突時,Windows CMD 用雙引號包整段、內部用單引號。

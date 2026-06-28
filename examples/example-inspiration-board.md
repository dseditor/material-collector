# 範例:靈感拼貼跨平台收集(賽博龐克街景)

**情境**:概念設計需要「賽博龐克霓虹街景」的構圖與配色靈感,跨 Pinterest(公開搜尋免登入)+ Behance(作品集)+ Dribbble(視覺風格),全部集中到一個主題資料夾。

## 步驟 1 — 釐清意圖
- 主題:`cyberpunk-street`
- 來源:Pinterest(公開搜尋,免登入)、Behance(精選作品)、Dribbble
- 條件:不限解析度(靈感為主),但排除動圖
- 數量:Pinterest ~50、Behance/Dribbble 各 ~30

## 步驟 2 — 先模擬看量(Pinterest 公開搜尋免登入)
```
gallery-dl --simulate --range "1-10" \
  "https://www.pinterest.com/search/pins/?q=cyberpunk%20street"
```
公開搜尋不需 cookies(實測 2026-06-28)。**僅當你要抓私密 board / 個人 feed** 才需登入,屆時加 `--cookies-from-browser firefox`(Windows 上 Firefox 最穩,見 `references/auth.md`)。

## 步驟 3 — 跨平台抓進同一主題資料夾
```
REM Pinterest(公開搜尋,免登入)
gallery-dl -D "F:/materials/cyberpunk-street" \
  --filename "{category}_{id}.{extension}" \
  --download-archive "F:/materials/cyberpunk-street/.archive.sqlite3" \
  --filter "extension not in ('gif','mp4','webm')" \
  --range "1-50" --sleep-request 2 \
  "https://www.pinterest.com/search/pins/?q=cyberpunk%20street"

REM Behance 搜尋作品集
gallery-dl -D "F:/materials/cyberpunk-street" \
  --filename "{category}_{id}.{extension}" \
  --download-archive "F:/materials/cyberpunk-street/.archive.sqlite3" \
  --range "1-30" --sleep-request 1.5 \
  "https://www.behance.net/search/projects?search=cyberpunk%20street"

REM Dribbble
gallery-dl -D "F:/materials/cyberpunk-street" \
  --filename "{category}_{id}.{extension}" \
  --download-archive "F:/materials/cyberpunk-street/.archive.sqlite3" \
  --range "1-30" --sleep-request 1.5 \
  "https://dribbble.com/search/cyberpunk"
```

## 步驟 4 — 組織
```
python assets/scripts/build_catalog.py "F:/materials/cyberpunk-street" --title "賽博龐克街景靈感板"
python assets/scripts/make_contactsheet.py "F:/materials/cyberpunk-street" --cols 6 --thumb 300
```

## 提醒
- Pinterest 圖品質參差,適合看構圖/配色,不適合當高解素材。
- 靈感類抓取尤其要 `--sleep-request`(Pinterest 建議 2 秒以上),避免被擋。
- 增量補抓:之後重跑同樣指令,封存檔會自動跳過已抓的圖,只補新的。

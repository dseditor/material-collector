# 範例:攝影實拍主題收集(手沖咖啡情境)

**情境**:設計師要做「手沖咖啡」情境的實拍素材牆,需要 ~40 張真實照片。

> **為什麼用 Flickr 而非 Unsplash/Pexels**:Unsplash(Anubis)、Pexels(Cloudflare)已被反爬牆擋死,gallery-dl 抓不到(見 `references/sites.md`)。實拍主題改用 **Flickr**(免登入、內建 public API key)。
> **注意來源對得上**:Flickr 適合「**具體攝影主題**」(咖啡、街景、植物、實物)。若是「**設計風格**」查詢(極簡室內、Japandi),Flickr 雜訊大,請改用 Pinterest(見另一個靈感板範例)。

## 步驟 1 — 釐清意圖
- 主題:`pour-over-coffee`
- 來源:**Flickr**(具體攝影主題,Flickr 強項)
- 條件:橫幅、寬 ≥ 1920
- 數量:~40 張

## 步驟 2 — 先模擬看量
```
gallery-dl --simulate --range "1-40" \
  --filter "width>=1920 and width>height" \
  "https://www.flickr.com/search/?text=pour%20over%20coffee"
```
確認抓到的數量與內容合理(Flickr 啟動會自動 `Retrieving public API key`,免設定)。

## 步驟 3 — 正式抓取
```
gallery-dl -D "F:/materials/pour-over-coffee" \
  --filename "{category}_{id}.{extension}" \
  --download-archive "F:/materials/pour-over-coffee/.archive.sqlite3" \
  --filter "width>=1920 and width>height" \
  --range "1-40" --sleep-request 1.5 \
  "https://www.flickr.com/search/?text=pour%20over%20coffee"
```
結果:`pour-over-coffee/` 內有 `flickr_*.jpg`,封存檔負責去重。

## 步驟 4 — 品質把關 + 輸出情緒板
```
python assets/scripts/make_contactsheet.py "F:/materials/pour-over-coffee" --cols 6 --thumb 320
python assets/scripts/build_catalog.py "F:/materials/pour-over-coffee" --title "手沖咖啡情境"
```
- 先看 `pour-over-coffee_contactsheet.png` **目視抽查**:剔除偏題/低品質,確認與主題相符再交付(見 `sites.md` 第四節)。
- `catalog.html`:瀏覽器開,逐張看 + 點圖連回原站。

## 用 .bat 一鍵版(可選)
```
collect.bat "pour-over-coffee" "https://www.flickr.com/search/?text=pour%20over%20coffee" 40 1920
```

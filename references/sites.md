# 平台清單、實測品質與來源選擇

本 skill 聚焦兩類來源:**攝影/實拍** 與 **靈感/拼貼**。
但「能下載」**不等於**「找得對」—— 同一句關鍵字在不同站會得到完全不同 domain 的內容。
所以選站要看**用途 + 實測品質 + 反爬牆狀態 + 內容安全**,不是看「它能不能抓」。

> **驗證基準(2026-06-28 實測)**:以一張「日式木質工業風廚房」參考圖,在各站各抓 5 張逐一檢視。
> 結論寫在下面每站的「實測品質」。重跑時若站台行為改變,請更新此檔的日期與判定。

---

## 〇、先看這張:用途 → 來源(最重要)

| 設計用途 | 首選 | 補充 | 別用 |
|---|---|---|---|
| **室內 / 建築 / 空間風格情緒板** | **Pinterest** | ArtStation(CG 補氛圍) | Wallhaven、Flickr |
| **CG / 概念美術 / 遊戲場景 / 渲染風** | **ArtStation** | Pinterest | Flickr |
| **真實攝影主題**(自然、街拍、實物、人像) | **Flickr** | 500px(限定網址) | Pinterest |
| **構圖 / 排版 / 配色 / UI 靈感** | Pinterest | Behance、Dribbble | — |
| **抽象 / 動漫 / 遊戲 桌布** | Wallhaven(限 SFW) | — | — |
| **高解可商用照片** | 官方 API(Unsplash/Pexels) | Flickr(看 license) | gallery-dl 直抓被擋 |

**一句話規則**:做設計/室內參考 → Pinterest 主力、ArtStation 補 CG;Flickr 只適合「具體攝影主題」;Wallhaven 不進設計流程。

---

## 一、反爬牆與登入狀態(2026-06-28 實測)

| 站台 | 免登入可抓 | 機制 / 備註 |
|---|---|---|
| **Pinterest** | ✅ | 公開搜尋直抓(結果上限約 358 張);**僅私密 board / 個人 feed 才需 cookies** |
| **Flickr** | ✅ | gallery-dl 內建 public API key,啟動自動取得,**連申請都不用**;大量抓才需自備 key |
| **ArtStation** | ✅ | 直接可抓 |
| **Wallhaven** | ✅ | 可抓,**但有 NSFW 風險,必須限制 purity(見第四節)** |
| **500px** | ⚠️ 部分 | API 通(回 200),但 `popular`/`discover`/搜尋頁不支援(extractor 把路徑當使用者名);**只吃 `500px.com/<user>` 或單張/gallery URL** |
| **Unsplash** | ❌ 被擋 | **Anubis 工作量證明**(JS 挑戰),401;gallery-dl 不跑 JS 過不了 → 改走官方 API |
| **Pexels** | ❌ 被擋 | **Cloudflare 挑戰**,403/520 → 改走官方 API |

> 共通原理:擋 gallery-dl 的是「需瀏覽器跑 JS 解題」的反爬牆(Anubis / Cloudflare)。gallery-dl 是純 HTTP client,不執行 JS,**換 IP、加 sleep、餵 cookie 都救不了**(cookie 綁 UA+IP+時效)。遇到這類站,改用官方 API。

---

## 二、攝影 / 實拍

### Flickr ✅(免登入,本 skill 攝影主力)
- 搜尋:`https://www.flickr.com/search/?text=<關鍵字>`
- 使用者相簿:`https://www.flickr.com/photos/<user>/albums`
- extractor:`flickr` / 可篩:`width`、`height`、`views`、`tags`、`license`
- **實測品質**:抓「具體攝影主題」很好(真實大圖、CC 授權多)。但**「風格美學」查詢會踩雷** —— 測「japanese wood kitchen」時 5 張有 3 張是娃娃屋微縮模型(社群 tag 雜訊)。→ 適合「拍到什麼東西」,不適合「某種設計風格」。

### 500px ⚠️(限定網址)
- 使用者:`https://500px.com/<user>`、單張:`https://500px.com/photo/<id>/...`
- extractor:`500px`;高解攝影,適合 `--filter "width>=3000"`
- **注意**:`popular`/`discover`/搜尋瀏覽頁**不支援**會報錯,只給具體使用者/作品 URL。

### Unsplash ❌ / Pexels ❌(被反爬牆擋 → 官方 API)
- gallery-dl 的 extractor 是爬網頁,已被 Anubis / Cloudflare 擋死(見第一節)。
- 真要用:走**官方免費 API**(額度大、合法),不經 gallery-dl。需要時可另寫小腳本放 `assets/scripts/`。

---

## 三、靈感 / 拼貼

### Pinterest ✅(免登入,本 skill 設計情緒板主力)
- 搜尋:`https://www.pinterest.com/search/pins/?q=<關鍵字>`
- 看板:`https://www.pinterest.com/<user>/<board>/`、單一 pin:`https://www.pinterest.com/pin/<id>/`
- extractor:`pinterest`
- **實測品質**:做室內/設計情緒板**命中率最高**(測 5/5 全中主題)。
- **⚠️ 已知雜訊**:搜尋結果常混入**帶大字的行銷拼圖**(「20 Japandi Kitchens」這種 infographic pin),測時 5 張有 3 張帶文字。情緒板需剔除這類圖(見第四節)。
- 登入只在抓**私密 board / 個人 feed** 時需要(見 `auth.md`)。

### ArtStation ✅(免登入,CG / 概念美術)
- 搜尋:`https://www.artstation.com/search?query=<關鍵字>`
- 使用者:`https://www.artstation.com/<user>`、專案:`https://www.artstation.com/artwork/<hash>`
- extractor:`artstation`
- **實測品質**:CG 室內/場景**氛圍極貼近**(測 4/5 中)。但兩個特性要知道:**(1) 是 3D 渲染/概念美術,不是實拍照**;**(2) 同一專案會一次給多張**(測時 5 張有 4 張來自同 1 個專案 id)→ 想要多元來源要多翻幾頁或換關鍵字。

### Behance / Dribbble(免登入,未在本輪驗證)
- Behance:`https://www.behance.net/<user>`、`https://www.behance.net/gallery/<id>/<slug>`(extractor:`behance`)
- Dribbble:`https://dribbble.com/<user>`、`https://dribbble.com/shots/<id>`(extractor:`dribbble`)
- 適合完整作品集 / UI 視覺。**本輪未實測品質**,使用前先 `--simulate` 抽查。

### Tumblr(需 API key 才完整,未在本輪驗證)
- 標籤:`https://<blog>.tumblr.com/tagged/<tag>`(extractor:`tumblr`),大量抓需 API key(見 `auth.md`)。

### Wallhaven 🚫(桌布站,**不適合設計參考**)
- 搜尋:`https://wallhaven.cc/search?q=<關鍵字>`(extractor:`wallhaven`)
- **實測品質**:做室內設計參考 **0/5 中** —— 內容以動漫/遊戲/像素/抽象桌布為主,且**測時噴出 1 張裸圖**。
- 只在「要抽象/動漫/遊戲桌布」時用,且**務必限制 purity(見第四節)**。設計/室內查詢請改用 Pinterest。

---

## 四、內容安全與品質保證(交付別的 agent 必讀)

這個 skill 會被別的 agent 使用,預設查詢就可能噴出不當或低品質內容,所以**搜尋後一定要做品質/安全把關**:

1. **Wallhaven 強制只取 SFW**:URL 一律帶 `&purity=100`(僅安全)+ 限定 `&categories`,例:
   ```
   https://wallhaven.cc/search?q=<關鍵字>&purity=100&categories=111
   ```
   `purity=100` = 只 SFW;`010`/`001` 會帶進 sketchy/NSFW。設計用途**直接別用 Wallhaven**最保險。
2. **Pinterest 去文字拼圖**:搜尋結果含 infographic 行銷拼圖(整張大字)。做情緒板前人工/規則剔除,或優先選沒有文字浮層的乾淨圖。
3. **抓完先抽看再交付**:正式情緒板/素材庫前,用 `make_contactsheet.py` 拼成一張縮圖牆**目視檢查**(見 `postprocess.md`),確認與主題相符、無不當內容,再交給使用者。
4. **來源對不上就換站**:若某站結果偏題率高(像 Flickr 抓設計風格、Wallhaven 抓室內),不要硬抓,回第〇節換對的來源。

---

## 注意事項
- 各平台 `{category}` 值即 extractor 名稱(`pinterest`、`flickr`、`artstation`...),會出現在 `--filename "{category}_{id}"` 前綴,方便回溯出處。
- 搜尋頁可能無限翻頁,**務必**配 `--range "1-N"` 或 `-A N`。
- gallery-dl 支援 300+ 站,完整清單 `gallery-dl --list-extractors`;不確定某站怎麼寫,先 `gallery-dl --simulate "<你在瀏覽器看到的URL>"`。

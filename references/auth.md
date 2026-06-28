# 登入與授權設定

**先確認到底需不需要登入。** 本 skill 已驗證的免費來源中,**大多數公開內容免登入直接可抓**(見 `sites.md` 第一節)。登入/cookies 只在這些情況才需要:

- **私密內容**:你自己的 Pinterest 私密 board、追蹤的個人 feed。
- **大量/搜尋抓取的 API**:Flickr、Tumblr 大量抓取建議自備 API key(內建額度有限)。
- **公開內容免登入**:Pinterest 公開搜尋、Flickr 搜尋、ArtStation 都**不需要**登入(實測 2026-06-28)。

> **通則**:在瀏覽器**無痕視窗**(未登入)看得到的頁面,gallery-dl 就抓得到,不必設 cookies。一定要登入才看得到的(私密 board、個人 feed)才需要下面的方法。

---

## 方法一:瀏覽器 cookies(抓私密內容時用)

讓 gallery-dl 直接讀你瀏覽器**已登入**的 cookies。注意 cookies 是**按瀏覽器**綁定的 —— 你在哪個瀏覽器登入,就指向哪個。

### 命令列臨時用
```
gallery-dl --cookies-from-browser firefox "<URL>"
```

### ⚠️ Windows 各瀏覽器實測差異(2026-06-28)
| 瀏覽器 | 實測 | 建議 |
|---|---|---|
| **Firefox** | ✅ 乾淨讀出(不需關閉瀏覽器) | **Windows 首選** |
| **Chrome** | ❌ `Failed to decrypt cookie (DPAPI)` —— 新版 App-Bound 加密,gallery-dl 解不開 | 改用 cookies.txt |
| **Edge** | ⚠️ 開著時 `Permission denied`(檔案被鎖) | **先完全關閉 Edge** 再跑 |

> 新版 Chrome/Edge 的 cookie 加密讓 `--cookies-from-browser` 常失敗;若你用 Chrome/Edge 登入,**最保險走下面的 cookies.txt**。

### 用匯出的 cookies.txt(繞過加密/鎖檔,最穩)
用瀏覽器擴充套件(如「Get cookies.txt LOCALLY」)從**你登入的那個瀏覽器**匯出後:
```
gallery-dl --cookies "C:/path/cookies.txt" "<URL>"
```

### 寫進 config.json(長期)
```json
{
  "extractor": {
    "pinterest": { "cookies": ["firefox"] }
  }
}
```

> **注意**:cookies 等同你的登入狀態,別把含 cookies 的設定檔分享出去。

---

## 方法二:API 金鑰 / OAuth(大量抓取)

### Flickr(大量抓取/搜尋建議設,但非必須)
gallery-dl 已內建 public API key,**一般搜尋免設定**。只有大量抓取要更高額度時才申請:
1. 到 https://www.flickr.com/services/apps/create/ 申請 API key。
2. 寫進 config:
```json
{ "extractor": { "flickr": { "api-key": "你的KEY", "api-secret": "你的SECRET" } } }
```

### Tumblr(大量抓取需 API key)
1. 到 https://www.tumblr.com/oauth/apps 申請。
2. 寫進 config:
```json
{ "extractor": { "tumblr": { "api-key": "...", "api-secret": "..." } } }
```

### Unsplash / Pexels(gallery-dl 抓不到 → 走官方 API)
這兩站已被反爬牆擋死(Unsplash=Anubis、Pexels=Cloudflare,見 `sites.md`),**cookies 也救不了**(挑戰 cookie 綁 UA+IP、時效短)。要用請走**官方免費 API**,不經 gallery-dl:
- Unsplash:https://unsplash.com/developers
- Pexels:https://www.pexels.com/api/

---

## 各平台快速對照(2026-06-28 實測)

| 平台 | 公開內容 | 搜尋/大量 | 建議方式 |
|---|---|---|---|
| **Pinterest** | ✅ 免登入 | ✅ 免登入(公開搜尋) | 公開直抓;**僅私密 board/feed** 才 `--cookies-from-browser firefox` |
| **Flickr** | ✅ 免登入 | ✅ 內建 key | 直抓;大量再自備 api-key |
| **ArtStation** | ✅ 免登入 | ✅ | 直抓 |
| **Wallhaven** | ✅ 免登入 | ✅ | 直抓,但 `&purity=100`(NSFW 風險) |
| **500px** | ✅ 限定網址 | ⚠️ 不支援搜尋頁 | 只給 `<user>`/單張 URL |
| **Unsplash** | ❌ Anubis 擋 | ❌ | 官方 API |
| **Pexels** | ❌ Cloudflare 擋 | ❌ | 官方 API |
| **Tumblr** | 部分 | 需 API | api-key |

## 除錯
- 抓到空的或 401/403?→ 先判斷是「需登入」還是「反爬牆」:
  - 轉址到 `.within.website` / 提到 Anubis = 工作量證明牆(Unsplash)→ 走官方 API,別試 cookies。
  - 提到 Cloudflare challenge / 520 = Cloudflare 牆(Pexels)→ 走官方 API。
  - 單純 401/403 無上述字樣 = 八成需登入 → 試 `--cookies-from-browser firefox`。
- cookies 讀取失敗(`DPAPI` / `Permission denied`)?→ 見方法一的 Windows 差異表,改 Firefox 或 cookies.txt。
- 仍失敗?加 `-v` 看詳細錯誤訊息。

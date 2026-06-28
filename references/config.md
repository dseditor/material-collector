# config.json 設定檔

把常用設定寫進 config 檔,就不必每次都打一長串參數。搭配 `assets/config.template.json` 使用。

## 設定檔位置(Windows)

gallery-dl 會依序找:
1. `%APPDATA%\gallery-dl\config.json`(全域,建議放這)
2. `%USERPROFILE%\gallery-dl.conf`
3. 當前目錄 `./gallery-dl.conf`
4. 命令列 `--config "路徑"` 指定

把 `assets/config.template.json` 複製到 `%APPDATA%\gallery-dl\config.json`(資料夾不存在就先建立),再依需要修改。

> 命令列參數會**覆蓋** config 設定,方便臨時調整。

## 範本重點說明

`assets/config.template.json` 已預先調校給「素材收集」情境,重點欄位:

```jsonc
{
    "extractor": {
        "base-directory": "F:/materials/",   // 素材根目錄
        "archive": "F:/materials/.archive.sqlite3", // 全域去重封存
        "sleep-request": 1.5,                 // 每次請求間隔(禮貌限速)
        "retries": 4,
        "timeout": 30,
        "skip": true,                          // 已存在就跳過

        "filename": "{category}_{id}.{extension}",
        "directory": ["{category}", "{search_tags}"],

        // 各平台個別覆蓋(已驗證可用的來源)
        "pinterest":  { "directory": ["{category}", "{board[name]}"] },
        "flickr":     { "directory": ["{category}", "{user[username]}"] },
        "artstation": { "directory": ["{category}", "{user[username]}"], "filter": "width >= 1920" },

        "postprocessors": []   // 預設關;需要時見 postprocess.md
    },
    "downloader": {
        "rate": "2M"           // 限速 2MB/s,對站台友善
    },
    "output": {
        "mode": "auto",
        "progress": true
    }
}
```

## 常用調整

| 想做的事 | 改哪裡 |
|---|---|
| 換素材根目錄 | `base-directory` |
| 全域去重 | `archive`(設成檔案路徑) |
| 全域最低解析度 | 在 `extractor` 加 `"filter": "width>=1920"` |
| 某平台專屬規則 | 在 `extractor.<平台名>` 內覆蓋 |
| 開啟 metadata sidecar | 見 `postprocess.md` 的 metadata postprocessor |
| 加 cookies / API key | 見 `auth.md` |

## 驗證設定有沒有生效
```
gallery-dl --simulate -K "<URL>"
```
若想確認讀到哪個 config:加 `-v`(verbose)看啟動訊息會列出載入的設定檔路徑。

## 注意
- JSON 不能有註解(上面 jsonc 只是說明用),實際 `assets/config.template.json` 是純 JSON。
- Windows 路徑用正斜線 `/` 或雙反斜線 `\\`,單反斜線會被當跳脫字元。
- 改完用 `--simulate` 先測,確認沒打錯造成全站亂抓。

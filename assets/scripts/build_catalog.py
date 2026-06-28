#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_catalog.py — 掃描素材資料夾,產生可瀏覽的 HTML 索引(縮圖牆 + 出處連結)。

特色:
  - 純標準函式庫,不需安裝任何套件。
  - 若圖片旁有 gallery-dl 的 metadata sidecar(<檔名>.json),會自動讀出來源網址與作者。
  - 縮圖直接用瀏覽器縮放本機原圖(不另外產生縮圖檔)。

用法:
  python build_catalog.py "F:/materials/極簡室內"
  python build_catalog.py "F:/materials/極簡室內" --output board.html --title "極簡室內情緒板"

輸出:
  在目標資料夾內產生 catalog.html(或 --output 指定的檔名),用瀏覽器開啟即可。
"""

import argparse
import html
import json
import os
import sys

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".avif"}


def find_sidecar(image_path):
    """gallery-dl metadata 可能命名為 <檔名>.json 或 <檔名.副檔名>.json,兩種都試。"""
    candidates = [
        os.path.splitext(image_path)[0] + ".json",  # photo.json
        image_path + ".json",                        # photo.jpg.json
    ]
    for c in candidates:
        if os.path.isfile(c):
            try:
                with open(c, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                return None
    return None


def extract_source(meta):
    """從 metadata 嘗試找出來源網址與作者,欄位名各平台不同,逐一嘗試。"""
    if not isinstance(meta, dict):
        return None, None
    url = None
    for key in ("url", "page_url", "post_url", "webpage_url", "link"):
        if meta.get(key):
            url = meta[key]
            break
    author = None
    for key in ("author", "username", "user", "uploader", "creator", "blog_name"):
        val = meta.get(key)
        if isinstance(val, dict):
            val = val.get("name") or val.get("username")
        if val:
            author = val
            break
    return url, author


def collect_images(folder):
    items = []
    for root, _dirs, files in os.walk(folder):
        for name in sorted(files):
            ext = os.path.splitext(name)[1].lower()
            if ext not in IMAGE_EXTS:
                continue
            full = os.path.join(root, name)
            rel = os.path.relpath(full, folder).replace("\\", "/")
            meta = find_sidecar(full)
            url, author = extract_source(meta)
            items.append({"rel": rel, "name": name, "url": url, "author": author})
    return items


def render_html(items, title):
    cards = []
    for it in items:
        src = html.escape(it["rel"])
        caption_parts = []
        if it["author"]:
            caption_parts.append(html.escape(str(it["author"])))
        caption = " · ".join(caption_parts) if caption_parts else html.escape(it["name"])
        if it["url"]:
            link = html.escape(it["url"])
            caption = f'<a href="{link}" target="_blank" rel="noopener">{caption} ↗</a>'
        cards.append(
            f'<figure><a href="{src}" target="_blank" rel="noopener">'
            f'<img loading="lazy" src="{src}" alt=""></a>'
            f'<figcaption>{caption}</figcaption></figure>'
        )
    body = "\n".join(cards)
    safe_title = html.escape(title)
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{safe_title}</title>
<style>
  :root {{ color-scheme: light dark; }}
  body {{ font-family: "Segoe UI", "Microsoft JhengHei", sans-serif; margin: 0; padding: 24px; background:#111; color:#eee; }}
  h1 {{ font-size: 20px; font-weight: 600; margin: 0 0 4px; }}
  .meta {{ color:#888; font-size: 13px; margin-bottom: 20px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 12px; }}
  figure {{ margin: 0; background:#1c1c1c; border-radius: 10px; overflow: hidden; }}
  figure img {{ width: 100%; height: 200px; object-fit: cover; display: block; background:#222; }}
  figcaption {{ font-size: 12px; color:#aaa; padding: 8px 10px; word-break: break-all; }}
  figcaption a {{ color:#7db8ff; text-decoration: none; }}
</style>
</head>
<body>
  <h1>{safe_title}</h1>
  <div class="meta">共 {len(items)} 張素材</div>
  <div class="grid">
{body}
  </div>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="產生素材資料夾的 HTML 縮圖索引")
    ap.add_argument("folder", help="素材資料夾路徑")
    ap.add_argument("--output", "-o", default="catalog.html", help="輸出檔名(預設 catalog.html)")
    ap.add_argument("--title", "-t", default=None, help="標題(預設用資料夾名)")
    args = ap.parse_args()

    folder = os.path.abspath(args.folder)
    if not os.path.isdir(folder):
        print(f"[錯誤] 找不到資料夾:{folder}", file=sys.stderr)
        return 1

    title = args.title or os.path.basename(folder.rstrip("\\/")) or "素材索引"
    items = collect_images(folder)
    if not items:
        print(f"[提示] 資料夾內沒有找到圖片:{folder}")
        return 0

    out_path = os.path.join(folder, args.output)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(render_html(items, title))
    print(f"[完成] 已產生索引:{out_path}({len(items)} 張)")
    print("       用瀏覽器開啟即可瀏覽。")
    return 0


if __name__ == "__main__":
    sys.exit(main())

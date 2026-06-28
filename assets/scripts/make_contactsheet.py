#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
make_contactsheet.py — 把素材資料夾的圖排成一張情緒板 / 縮圖牆 PNG。

需要 Pillow:若未安裝,請使用者執行  python -m pip install --user Pillow
(請勿由 Claude 直接安裝套件。)

用法:
  python make_contactsheet.py "F:/materials/極簡室內"
  python make_contactsheet.py "F:/materials/極簡室內" --cols 6 --thumb 320 --output mood.png

參數:
  --cols    每列張數(預設 5)
  --thumb   每張縮圖邊長像素(預設 280,正方形裁切)
  --gap     縮圖間距像素(預設 8)
  --bg      背景色(預設 #111111)
  --output  輸出檔名(預設 <資料夾名>_contactsheet.png)
  --max     最多放幾張(預設 0 = 全部)
"""

import argparse
import os
import sys

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".avif"}


def collect_images(folder, limit):
    paths = []
    for root, _dirs, files in os.walk(folder):
        for name in sorted(files):
            if os.path.splitext(name)[1].lower() in IMAGE_EXTS:
                paths.append(os.path.join(root, name))
    if limit and limit > 0:
        paths = paths[:limit]
    return paths


def crop_square(img, size):
    """置中裁成正方形再縮放,讓情緒板每格大小一致。"""
    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    img = img.crop((left, top, left + side, top + side))
    return img.resize((size, size))


def main():
    ap = argparse.ArgumentParser(description="把素材資料夾排成情緒板 PNG")
    ap.add_argument("folder", help="素材資料夾路徑")
    ap.add_argument("--cols", type=int, default=5, help="每列張數(預設 5)")
    ap.add_argument("--thumb", type=int, default=280, help="縮圖邊長(預設 280)")
    ap.add_argument("--gap", type=int, default=8, help="間距(預設 8)")
    ap.add_argument("--bg", default="#111111", help="背景色(預設 #111111)")
    ap.add_argument("--output", "-o", default=None, help="輸出檔名")
    ap.add_argument("--max", type=int, default=0, help="最多張數(0=全部)")
    args = ap.parse_args()

    try:
        from PIL import Image
    except ImportError:
        print("[錯誤] 需要 Pillow。請執行:python -m pip install --user Pillow", file=sys.stderr)
        return 1

    folder = os.path.abspath(args.folder)
    if not os.path.isdir(folder):
        print(f"[錯誤] 找不到資料夾:{folder}", file=sys.stderr)
        return 1

    paths = collect_images(folder, args.max)
    if not paths:
        print(f"[提示] 資料夾內沒有找到圖片:{folder}")
        return 0

    cols = max(1, args.cols)
    rows = (len(paths) + cols - 1) // cols
    t, gap = args.thumb, args.gap
    sheet_w = cols * t + (cols + 1) * gap
    sheet_h = rows * t + (rows + 1) * gap

    sheet = Image.new("RGB", (sheet_w, sheet_h), args.bg)

    placed = 0
    for idx, p in enumerate(paths):
        try:
            with Image.open(p) as im:
                im = im.convert("RGB")
                thumb = crop_square(im, t)
        except Exception as e:  # 壞檔跳過,不中斷整體
            print(f"[略過] 無法讀取 {os.path.basename(p)}:{e}")
            continue
        r, c = divmod(placed, cols)
        x = gap + c * (t + gap)
        y = gap + r * (t + gap)
        sheet.paste(thumb, (x, y))
        placed += 1

    if placed == 0:
        print("[提示] 沒有任何可用圖片。")
        return 0

    name = args.output or (os.path.basename(folder.rstrip("\\/")) + "_contactsheet.png")
    out_path = os.path.join(folder, name) if not os.path.isabs(name) else name
    sheet.save(out_path)
    print(f"[完成] 情緒板已輸出:{out_path}")
    print(f"       共 {placed} 張,{cols} 欄 x {rows} 列。")
    return 0


if __name__ == "__main__":
    sys.exit(main())

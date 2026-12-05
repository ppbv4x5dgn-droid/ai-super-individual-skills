#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""真实截图批处理：精选 → 缩放 → 裁掉平台弹窗 → 统一命名。

用法：
    python3 prepare_shots.py <源目录> <输出目录> --order 01,06,07 --width 1536
    python3 prepare_shots.py <源目录> <输出目录> --all

约定：
- UI 截图一律 PNG（编辑器里一像素不糊），照片/插画才转 JPEG q90 subsampling=0
- 长图按正文容器 677px 计，1536 宽足够 2x，再大只增加上传时间
- 平台弹窗（系统通知、营销横幅）用白/底色矩形覆盖，**只盖弹窗本体，别碰下面的按钮**
"""
import argparse, os
from PIL import Image, ImageDraw


def cover_rect(im, box, fill=None):
    """用矩形覆盖区域；fill 不传则取左上角像素色。"""
    rgb = im.convert('RGB')
    color = fill or rgb.getpixel((box[0] + 1, box[1] + 1))
    d = ImageDraw.Draw(rgb)
    d.rectangle(box, fill=color)
    return rgb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('dst')
    ap.add_argument('--order', default='')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--width', type=int, default=1536)
    ap.add_argument('--prefix', default='s')
    a = ap.parse_args()

    os.makedirs(a.dst, exist_ok=True)
    if a.all:
        names = sorted(f for f in os.listdir(a.src) if f.lower().endswith(('.png', '.jpg', '.jpeg')))
    else:
        names = ['图%s.png' % n.strip() for n in a.order.split(',') if n.strip()]

    for i, name in enumerate(names, 1):
        p = os.path.join(a.src, name)
        if not os.path.exists(p):
            print('[skip]', name); continue
        im = Image.open(p).convert('RGB')
        w, h = im.size
        if w > a.width:
            im = im.resize((a.width, round(h * a.width / w)), Image.LANCZOS)
        out = os.path.join(a.dst, '%s%02d.png' % (a.prefix, i))
        im.save(out, optimize=True)
        print('%-16s -> %-14s %sx%s %dKB' % (name, os.path.basename(out), *im.size,
                                             os.path.getsize(out)//1024))


if __name__ == '__main__':
    main()

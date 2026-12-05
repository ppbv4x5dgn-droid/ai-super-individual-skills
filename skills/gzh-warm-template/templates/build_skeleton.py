#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""深度长文 · 暖纸版式 —— 骨架
用法：复制本文件，只改 CONFIG（标题/眉标/副题/图片）与 BODY 段落，其余不要动。
产出 class 版 HTML，再用 scripts/inline_style.py 转内联版注入公众号。
"""
import base64, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(BASE, 'assets')          # 图片目录

# ============ 必改区 ============
CFG = {
    'kicker': '长青稿 01 · 主题标签',
    'title_l1': '第一行标题，',            # 建议两行，<br> 断
    'title_l2': '第二行把话说完',
    'sub': '—— 一句副题，说清这篇文章从哪来',
    'meta': '你的公众号 · 2026-01-01',
    'hero': 'hero.jpg',                    # 1536×940
    'sign': '如果这篇对你有一点用，<br>可以转给那个正好需要它的人。',
    'cta': '也欢迎点赞、收藏、分享，一键三连。<br>我们下次见。',
    'note': '本文由 AI 辅助整理与写作，观点与经历为本人所有。',
}

def src(name):
    """有 http 直用；本地文件转 base64；文件不存在返回空串（骨架可空跑）。"""
    if not name: return ''
    if name.startswith('http'): return name
    p = os.path.join(A, name)
    if not os.path.exists(p):
        print('[warn] 图片不存在，留空位:', p)
        return ''
    ext = 'png' if p.endswith('.png') else 'jpeg'
    with open(p, 'rb') as f:
        return 'data:image/%s;base64,%s' % (ext, base64.b64encode(f.read()).decode())

# ============ 组件（不要改） ============
def sec(no, t):  return '<h2><span class="no">%s</span>%s</h2>' % (no, t)
def fig(img, cap=''):
    c = '<div class="cap">%s</div>' % cap if cap else ''
    return '<div class="fig"><img src="%s">%s</div>' % (src(img), c)
def card(t, q, d=''):
    dd = '<div class="d">%s</div>' % d if d else ''
    return '<div class="card"><div class="t">%s</div><div class="q">%s</div>%s</div>' % (t, q, dd)
def quote(txt, by=''):
    b = '<span class="by">%s</span>' % by if by else ''
    return '<div class="quote">%s%s</div>' % (txt, b)
def trio(rows):
    """rows: [(标签, [段落...]), ...] 第三个自动用陶土标签"""
    out = []
    for lab, ps in rows:
        body = ''.join('<p%s>%s</p>' % (' class="last"' if i == len(ps)-1 else '', p) for i, p in enumerate(ps))
        out.append('<div class="row"><span class="lab">%s</span>%s</div>' % (lab, body))
    return '<div class="trio">%s</div>' % ''.join(out)
def endcard(lead, big, tail):
    return ('<div class="endcard"><p>%s</p><p class="big">%s</p><p class="last">%s</p></div>'
            % (lead, big, tail))

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#F4F1EA;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:677px;margin:0 auto;background:#FFFFFF}
img{display:block;width:100%;height:auto}
.titlebar{background:#2B2620;padding:34px 28px 30px}
.titlebar .kick{color:#B9AE9C;font-size:12px;letter-spacing:3px;margin-bottom:16px}
.titlebar h1{color:#F7F2E8;font-size:25px;line-height:1.6;font-weight:600;letter-spacing:.5px}
.titlebar .sub{color:#A99C86;font-size:13.5px;line-height:1.9;margin-top:14px}
.body{padding:34px 28px 8px;color:#33312C;font-size:16px;line-height:1.95;letter-spacing:.02em}
.meta{color:#8C8578;font-size:12px;letter-spacing:1.5px;padding-bottom:22px;margin-bottom:26px;border-bottom:1px solid #EDE7DB}
p{margin:0 0 22px}
p.last{margin-bottom:0}
.lede{font-size:16.5px;color:#2A2823}
.hl{background:linear-gradient(180deg,transparent 62%,#F3E3C8 62%);padding:0 1px}
.strong{font-weight:600;color:#1B1A17}
h2{font-size:19px;line-height:1.7;font-weight:600;color:#1B1A17;margin:44px 0 22px;letter-spacing:.3px}
h2 .no{display:inline-block;background:#A65A3E;color:#FFF8EF;font-size:13px;line-height:26px;width:26px;text-align:center;margin-right:11px;vertical-align:2px;letter-spacing:0}
h3{font-size:16.5px;font-weight:600;color:#1B1A17;margin:30px 0 14px}
.quote{background:#F7F4EC;border-left:3px solid #3D5A4C;padding:20px 22px;margin:26px 0;color:#3A3833;font-size:16px;line-height:1.95}
.quote .by{display:block;margin-top:12px;color:#8C8578;font-size:12.5px;letter-spacing:.5px}
.fig{margin:30px 0}
.fig img{border:1px solid #E6E0D4}
.cap{color:#8C8578;font-size:12px;line-height:1.8;margin-top:10px;text-align:center}
.cards{margin:26px 0}
.card{border:1px solid #E6E0D4;background:#FDFBF7;padding:20px 22px;margin-bottom:14px}
.card .t{color:#A65A3E;font-size:13px;letter-spacing:2px;margin-bottom:10px;font-weight:600}
.card .q{color:#2A2823;font-size:16px;line-height:1.9}
.card .d{color:#6B655A;font-size:14.5px;line-height:1.9;margin-top:8px}
.trio{margin:26px 0}
.trio .row{border-top:1px solid #EDE7DB;padding:20px 0}
.trio .row:first-child{border-top:none;padding-top:0}
.trio .lab{display:inline-block;background:#3D5A4C;color:#F3F0E7;font-size:12.5px;letter-spacing:1.5px;padding:4px 12px;margin-bottom:12px}
.trio .row:nth-child(3) .lab{background:#A65A3E}
.divider{text-align:center;color:#C4BBA9;letter-spacing:8px;font-size:14px;margin:40px 0}
.endcard{background:#2B2620;padding:32px 26px;margin:34px 0 26px}
.endcard p{color:#D8CFBD;font-size:16px;line-height:2.05;margin-bottom:18px}
.endcard p.last{margin-bottom:0}
.endcard .big{color:#F7F2E8;font-size:19px;line-height:1.85;font-weight:600}
.tail{padding:6px 28px 34px}
.sign{color:#8C8578;font-size:13px;line-height:2;text-align:center;margin:26px 0 20px}
.cta{background:#F7F4EC;border:1px solid #E6E0D4;padding:22px;text-align:center;color:#4A463D;font-size:15px;line-height:2}
.note{color:#A29A89;font-size:11.5px;line-height:1.9;text-align:center;margin-top:22px}
"""

# ============ 正文（改这里） ============
B = []
B.append('<p class="lede">第一段引子，用一句具体的场景把读者拽进来。</p>')
B.append('<p>第二段。短句。空行。</p>')
B.append('<p>关键判断放这里：<span class="hl">这句话会被黄色高亮。</span></p>')
B.append(sec('一', '第一个小标题'))
B.append('<p>论述……</p>')
B.append(fig('p1.jpg', '图注：一句话说清这张图在讲什么'))
B.append(sec('二', '第二个小标题'))
B.append(quote('被引用的原话放这里。', '—— 出处，日期'))
B.append('<div class="cards">%s%s</div>' % (card('标签', '问句一？'), card('标签', '问句二？')))
B.append(sec('三', '第三个小标题'))
B.append(trio([('第一种 · 某某', ['描述。', '效果是：……', '代价是：……'])]))
B.append('<div class="divider">· · ·</div>')
B.append(sec('末', '最后'))
B.append(endcard('一句引导。', '大字提问，<br>建议两行。', '收尾一句。'))

HTML = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><style>%s</style></head>
<body><div class="wrap">
<div class="hero"><img src="%s"></div>
<div class="titlebar">
<div class="kick">%s</div>
<h1>%s<br>%s</h1>
<div class="sub">%s</div>
</div>
<div class="body">
<div class="meta">%s</div>
%s
</div>
<div class="tail">
<div class="sign">%s</div>
<div class="cta">%s</div>
<div class="note">%s</div>
</div>
</div></body></html>
""" % (CFG['title_l1'] + CFG['title_l2'], CSS, src(CFG['hero']), CFG['kicker'],
       CFG['title_l1'], CFG['title_l2'], CFG['sub'], CFG['meta'], '\n'.join(B),
       CFG['sign'], CFG['cta'], CFG['note'])

out = sys.argv[1] if len(sys.argv) > 1 else 'article_class.html'
open(out, 'w', encoding='utf-8').write(HTML)
print('written', out, len(HTML), 'bytes')

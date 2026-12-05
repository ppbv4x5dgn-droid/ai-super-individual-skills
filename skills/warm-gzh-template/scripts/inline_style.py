#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 class 版 HTML 转成全内联版：公众号编辑器会剥 <style>，样式必须落在每个元素上。
只改壳，不动一个字。
"""
import re, sys, json
from html.parser import HTMLParser

STY = {
 'wrap':'max-width:677px;margin:0 auto;',
 'hero':'',
 'titlebar':'background:#2B2620;padding:34px 28px 30px;',
 'kick':'color:#B9AE9C;font-size:12px;letter-spacing:3px;margin-bottom:16px;',
 'sub':'color:#A99C86;font-size:13.5px;line-height:1.9;margin-top:14px;',
 'body':'padding:34px 28px 8px;color:#33312C;font-size:16px;line-height:1.95;letter-spacing:.02em;',
 'meta':'color:#8C8578;font-size:12px;letter-spacing:1.5px;padding-bottom:22px;margin-bottom:26px;border-bottom:1px solid #EDE7DB;',
 'hl':'background:linear-gradient(180deg,transparent 62%,#F3E3C8 62%);padding:0 1px;',
 'strong':'font-weight:600;color:#1B1A17;',
 'no':'display:inline-block;background:#A65A3E;color:#FFF8EF;font-size:13px;line-height:26px;width:26px;text-align:center;margin-right:11px;vertical-align:2px;letter-spacing:0;',
 'quote':'background:#F7F4EC;border-left:3px solid #3D5A4C;padding:20px 22px;margin:26px 0;color:#3A3833;font-size:16px;line-height:1.95;',
 'by':'display:block;margin-top:12px;color:#8C8578;font-size:12.5px;letter-spacing:.5px;',
 'fig':'margin:30px 0;',
 'cap':'color:#8C8578;font-size:12px;line-height:1.8;margin-top:10px;text-align:center;',
 'cards':'margin:26px 0;',
 'card':'border:1px solid #E6E0D4;background:#FDFBF7;padding:20px 22px;margin-bottom:14px;',
 't':'color:#A65A3E;font-size:13px;letter-spacing:2px;margin-bottom:10px;font-weight:600;',
 'q':'color:#2A2823;font-size:16px;line-height:1.9;',
 'd':'color:#6B655A;font-size:14.5px;line-height:1.9;margin-top:8px;',
 'trio':'margin:26px 0;',
 'row':'border-top:1px solid #EDE7DB;padding:20px 0;',
 'lab':'display:inline-block;background:#3D5A4C;color:#F3F0E7;font-size:12.5px;letter-spacing:1.5px;padding:4px 12px;margin-bottom:12px;',
 'lab3':'display:inline-block;background:#A65A3E;color:#FFF8EF;font-size:12.5px;letter-spacing:1.5px;padding:4px 12px;margin-bottom:12px;',
 'divider':'text-align:center;color:#C4BBA9;letter-spacing:8px;font-size:14px;margin:40px 0;',
 'endcard':'background:#2B2620;padding:32px 26px;margin:34px 0 26px;',
 'big':'color:#F7F2E8;font-size:19px;line-height:1.85;font-weight:600;',
 'tail':'padding:6px 28px 34px;',
 'sign':'color:#8C8578;font-size:13px;line-height:2;text-align:center;margin:26px 0 20px;',
 'cta':'background:#F7F4EC;border:1px solid #E6E0D4;padding:22px;text-align:center;color:#4A463D;font-size:15px;line-height:2;',
 'note':'color:#A29A89;font-size:11.5px;line-height:1.9;text-align:center;margin-top:22px;',
 'lede':'font-size:16.5px;color:#2A2823;',
}

TAGFIX = {
 ('h1',): 'color:#F7F2E8;font-size:25px;line-height:1.6;font-weight:600;letter-spacing:.5px;margin:0;',
 ('h2',): 'font-size:19px;line-height:1.7;font-weight:600;color:#1B1A17;margin:44px 0 22px;letter-spacing:.3px;',
 ('h3',): 'font-size:16.5px;font-weight:600;color:#1B1A17;margin:30px 0 14px;',
}

class Inliner(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []
        self.stack = []      # 父级 class 栈
        self.rowi = 0

    def _style_of(self, tag, cls):
        parents = [c for c in self.stack if c]
        # 图片
        if tag == 'img':
            if 'fig' in parents:
                return 'width:100%;display:block;height:auto;border:1px solid #E6E0D4;'
            return 'width:100%;display:block;height:auto;'
        # 段落
        if tag == 'p':
            base = 'margin:0 0 22px;'
            if 'endcard' in parents:
                base = 'color:#D8CFBD;font-size:16px;line-height:2.05;margin:0 0 18px;'
                if 'big' in cls.split():
                    base = 'color:#F7F2E8;font-size:19px;line-height:1.85;font-weight:600;margin:0 0 18px;'
            if 'last' in cls.split():
                base = base.replace('margin:0 0 22px;','margin:0;').replace('margin:0 0 18px;','margin:0;')
            if 'lede' in cls.split():
                base = STY['lede'] + base
            return base
        if tag in ('h1','h2','h3'):
            return TAGFIX[(tag,)]
        if tag == 'span':
            for k in ('no','hl','strong','by'):
                if k in cls.split():
                    return STY[k]
            return ''
        if tag == 'br':
            return ''
        # 容器
        for k in cls.split():
            if k == 'last':
                continue
            if k == 'lab' and 'row' in parents:
                # 第三个 row 用陶土色
                return STY['lab3'] if self.rowi == 3 else STY['lab']
            if k in STY:
                return STY[k]
        return ''

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        cls = d.get('class','')
        if tag == 'div' and 'row' in cls.split():
            self.rowi += 1
        style = self._style_of(tag, cls)
        if 'style' in d:
            style = (style + d['style']).strip()
        a = (' style="%s"' % style) if style else ''
        if tag == 'img':
            # 公众号编辑器只认 data-src，纯 src 的图会被 schema 剥掉
            src = d.get('src','')
            a = ' data-src="%s" src="%s"%s' % (src, src, a)
        self.out.append('<%s%s>' % (tag, a))
        if tag not in ('img','br','meta','link','hr','input'):
            self.stack.append(cls)

    def handle_startendtag(self, tag, attrs):
        d = dict(attrs); cls = d.get('class','')
        style = self._style_of(tag, cls)
        a = (' style="%s"' % style) if style else ''
        self.out.append('<%s%s/>' % (tag, a))

    def handle_endtag(self, tag):
        if tag not in ('img','br','meta','link','hr','input'):
            if self.stack: self.stack.pop()
        self.out.append('</%s>' % tag)

    def handle_data(self, data):
        self.out.append(data)

    def handle_entityref(self, name):
        self.out.append('&%s;' % name)

    def handle_charref(self, name):
        self.out.append('&#%s;' % name)

src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()
m = re.search(r'(<div class="wrap">)(.*)(</div></body>)', h, re.S)
frag = m.group(1) + m.group(2) + '</div>'
p = Inliner(); p.feed(frag)
inline = ''.join(p.out)
open(dst, 'w', encoding='utf-8').write(inline)
print('inline size', len(inline))
print('剩余 class 属性', inline.count('class='))
print('style 属性', inline.count('style='))

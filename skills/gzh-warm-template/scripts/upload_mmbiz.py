#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ego 通道：批量上传正文图到公众号编辑器，按上传顺序记录 mmbiz URL。

用法：
    python3 upload_mmbiz.py <图片相对路径清单json> <输出mmbiz.json> [ego_mp路径]
    图片清单：[{"key": "cover.jpg", "path": "/abs/cover.jpg"}, ...]

⚠️ 铁律（2026-11-26 排查 1 小时的真凶）：
    ego_mp.run() 返回的是 **JSON 解码后的值**，但若脚本里返回的是
    JSON.stringify(src) 字符串，Python 侧拿到的是带外层引号的 `"https://..."`。
    直接写进 data-src 会变成 data-src=""https://..."" —— 属性语法非法，
    公众号编辑器不报错，只把所有 img 的 src/data-src **静默剥成空**。
    所以这里统一 print(src) 返回裸字符串 + 落盘前再 json.loads 兜一层。
"""
import json, os, sys, time

def main():
    order = json.load(open(sys.argv[1], encoding='utf-8'))
    out = sys.argv[2]
    # ego_mp 适配器所在目录：优先命令行第 3 参，其次环境变量，最后取当前目录
    ego_mp_path = (sys.argv[3] if len(sys.argv) > 3
                   else os.environ.get('EGO_MP_DIR', '.'))
    sys.path.insert(0, ego_mp_path)
    import ego_mp

    def last_mmbiz():
        js = ('(() => {const imgs=[...document.querySelectorAll(".ProseMirror img")];'
              'const ok=imgs.filter(i=>i.src&&i.src.indexOf("mmbiz")>-1);'
              'return ok.length?ok[ok.length-1].src:"";})()')
        v = ego_mp.run(js)
        # 兜底：无论上游返回什么都拆掉外层引号
        if isinstance(v, str):
            v = v.strip()
            if v.startswith('"') and v.endswith('"'):
                v = json.loads(v)
        return v or ''

    mapping, last = {}, ''
    for item in order:
        key, path = item['key'], item['path']
        for _ in range(2):
            try:
                ego_mp.upload(path, wait_s=60); break
            except Exception as e:
                print('RETRY', key, str(e)[:100]); time.sleep(3)
        src = ''
        for _ in range(40):
            time.sleep(1.5)
            try: src = last_mmbiz()
            except Exception: continue
            if src and src != last: break
        mapping[key] = src; last = src
        print('%-22s -> %s' % (key, (src or 'EMPTY')[:80]))

    json.dump(mapping, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('DONE', sum(1 for v in mapping.values() if v), '/', len(order))

if __name__ == '__main__':
    main()

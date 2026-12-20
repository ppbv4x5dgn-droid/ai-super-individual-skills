#!/usr/bin/env python3
"""英语儿童卡通动物故事：词数校验 + 口播时长估算。

用法:
    python3 count_words.py --text "Bear is grumpy. VERY grumpy!"
    python3 count_words.py --file script.txt
    python3 count_words.py --json --file script.txt

口径:
  - 单词 = 字母/数字串，带撇号缩写算 1 个词（I'm = 1）
  - 去掉 [0-3s] 这类时间标记与 [舞台提示；--dialogue 时再去掉行首角色名（Cat:）
  - 时长估算 = 词数 / wps + pause * 句数 + extra_pause（默认 wps=2.25, pause=0.15s, extra_pause=0）
  - 可用 --extra-pause 额外计入总留白秒数（默认 0）
  - 目标区间默认 15–20 秒
"""
import argparse
import json
import re
import sys

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?])[\"'”’]?\s+|\n+")
DIALOGUE_SPEAKER_RE = re.compile(r"^[ \t]*[A-Za-z][A-Za-z .'\-]{0,22}:[ \t]*", re.M)


def analyze(text, wps=2.25, pause=0.15, max_sentence_words=7, extra_pause=0.0, dialogue=False):
    cleaned = re.sub(r"\[[^\]]*\]", " ", text)          # 去 [0-3s] 标记与舞台提示
    if dialogue:
        cleaned = DIALOGUE_SPEAKER_RE.sub("", cleaned)    # 去 "Cat:" 这类角色名
    cleaned = re.sub(r"[^A-Za-z0-9'\s.!?,;:\"\-]", " ", cleaned)  # 去中文/符号
    sentences = [s.strip() for s in SENT_SPLIT_RE.split(cleaned) if WORD_RE.search(s)]
    sentences = [s for s in sentences if WORD_RE.search(s)]
    words = WORD_RE.findall(cleaned)
    sent_word_counts = [len(WORD_RE.findall(s)) for s in sentences]
    longest = max(sent_word_counts, default=0)
    long_sentences = [s for s, n in zip(sentences, sent_word_counts) if n > max_sentence_words]
    total = len(words)
    est = round(total / wps + pause * len(sentences) + extra_pause, 1)
    return {
        "words": total,
        "sentences": len(sentences),
        "est_seconds": est,
        "wps": wps,
        "pause_per_sentence": pause,
        "extra_pause": extra_pause,
        "max_sentence_words": longest,
        "long_sentences": long_sentences,
    }


def main():
    ap = argparse.ArgumentParser()
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--text", default="")
    src.add_argument("--file", default="")
    ap.add_argument("--wps", type=float, default=2.25)
    ap.add_argument("--pause", type=float, default=0.15)
    ap.add_argument("--extra-pause", type=float, default=0.0, help="额外总停顿秒数（留白/停顿）")
    ap.add_argument("--dialogue", action="store_true", help="对白稿：忽略行首角色名（Cat:）后再计数")
    ap.add_argument("--min", type=float, default=15.0)
    ap.add_argument("--max", type=float, default=20.0)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        text = args.text

    r = analyze(text, args.wps, args.pause, extra_pause=args.extra_pause, dialogue=args.dialogue)
    ok = args.min <= r["est_seconds"] <= args.max
    r["target"] = [args.min, args.max]
    r["in_range"] = ok

    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print(f"words={r['words']} sentences={r['sentences']} est={r['est_seconds']}s "
              f"target={args.min:g}-{args.max:g}s -> {'OK' if ok else 'OUT OF RANGE'}")
        if r["long_sentences"]:
            print(f"WARN: {len(r['long_sentences'])} sentence(s) over 7 words:")
            for s in r["long_sentences"]:
                print("  -", s)
    sys.exit(0)


if __name__ == "__main__":
    main()

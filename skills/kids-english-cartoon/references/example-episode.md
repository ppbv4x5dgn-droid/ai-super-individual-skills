# 样例集：A1 Grumpy Bear（气鼓鼓的熊）

> 这是格式基准，不是唯一写法。所有数字来自实际运行 `scripts/count_words.py` 的结果。

## 元信息

- 编号：A1　单元：情绪认知 Feelings
- 标题：**Grumpy Bear** / 气鼓鼓的熊
- 画风：`flat-vector`（扁平矢量卡通）
- 时长：18.7s（分镜按 19s 取整）｜词数：37｜句数：15｜最长句：5 词
- 核心句型：**I'm grumpy! → Now I'm happy!**
- 关键词：grumpy 生气的 · happy 开心的 · honey 蜂蜜

## 英文逐字稿（配音只用这一块）

```
[0-3s]   Bear is grumpy. VERY grumpy!
[3-8s]   He stomps past the flowers. Hmph! Hmph!
         He stomps past the bees. Buzz, buzz!
[8-12s]  Plop! Honey drops on his nose.
[12-15s] Bear sniffs. Bear licks. Mmm!
[15-19s] "Now I'm happy!" says Bear. "SO happy!"
```

校验结果（`count_words.py --json`）：

```json
{"words": 37, "sentences": 15, "est_seconds": 18.7, "max_sentence_words": 5, "long_sentences": [], "in_range": true}
```

## 中文对照（仅家长参考，不配音、不上屏）

```
[0-3s]   熊很生气。非常非常生气！
[3-8s]   他跺着脚走过花丛。哼！哼！
         他跺着脚走过蜜蜂。嗡嗡，嗡嗡！
[8-12s]  啪嗒！蜂蜜滴到了他的鼻子上。
[12-15s] 熊闻了闻。熊舔了舔。嗯——！
[15-19s] “我开心啦！”熊说，“超级开心！”
```

## 结构拆解

| 段落 | 时间 | 对应句 | 作用 |
|---|---|---|---|
| Hook | 0–3s | Bear is grumpy. VERY grumpy! | 情绪 + 叠词抓耳 |
| Problem | 3–8s | He stomps past... Hmph! / ...Buzz, buzz! | 同一个动作重复两次，建立节奏 |
| Twist | 8–15s | Plop! Honey drops... / Bear sniffs. Bear licks. | 意外道具（蜂蜜）+ 反应三段式 |
| Chant | 15–19s | "Now I'm happy!" ... "SO happy!" | 复现句型收尾，情绪反转 |

## 角色描述块（跨镜原样复制）

```
Bear: a chubby round brown bear cub, lighter tan belly, small round ears, tiny black nose, no clothes
```

## 分镜表（5 镜）

| 镜号 | 时间 | 画面（角色+动作+道具） | 景别 / 表情 | 台词锚点 | 英文提示词 |
|---|---|---|---|---|---|
| S1 | 0–3s | wide：Bear 跺脚走进林间空地，两旁小花被震得歪向一边，头顶一小朵灰云 | wide / 皱眉鼓腮 | Bear is grumpy. VERY grumpy! | Bear: a chubby round brown bear cub, lighter tan belly, small round ears, tiny black nose, no clothes; stomping into a sunny forest clearing, little flowers bending, a tiny grey cloud over his head; grumpy frowning face; flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading, 9:16 vertical, kids cartoon, bright colors, no text, no watermark |
| S2 | 3–8s | medium：Bear 经过花丛又经过树上的蜂巢，几只小蜜蜂绕着他飞，蜂巢边挂着一滴将落未落的蜂蜜 | medium / 仍生气 | He stomps past the flowers... Buzz, buzz! | same Bear character; stomping past a flower patch and a hanging beehive, tiny bees buzzing around him, one golden honey drop about to fall from the hive edge; grumpy face; flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading, 9:16 vertical, kids cartoon, bright colors, no text, no watermark |
| S3 | 8–12s | insert 特写：一滴蜂蜜“啪嗒”落到 Bear 鼻尖，Bear 斗鸡眼盯着自己的鼻尖，惊讶 | close-up / 惊讶斗鸡眼 | Plop! Honey drops on his nose. | same Bear character; extreme close-up of his face, a golden honey drop landing with a small splat on his nose tip, eyes crossed looking at his nose, surprised expression; flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading, 9:16 vertical, kids cartoon, bright colors, no text, no watermark |
| S4 | 12–15s | close-up：Bear 嗅一下、伸舌头舔掉蜂蜜，眼睛睁大，露出笑容，头顶小灰云“噗”地散开 | close-up / 惊喜转笑 | Bear sniffs. Bear licks. Mmm! | same Bear character; close-up, Bear sniffing then licking honey off his nose with his tongue, eyes wide, big happy smile, the tiny grey cloud puffing away above his head; flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading, 9:16 vertical, kids cartoon, bright colors, no text, no watermark |
| S5 | 15–19s | medium：Bear 在花丛间开心蹦跳，向日葵朝他点头，右下角叶片上停着一只小瓢虫（系列彩蛋） | medium / 开心大笑 | "Now I'm happy!" says Bear. "SO happy!" | same Bear character; medium shot, Bear hopping happily among sunflowers, arms up, big open smile; a tiny red ladybug sitting on a leaf in the bottom-right corner; flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading, 9:16 vertical, kids cartoon, bright colors, no text, no watermark |

## 交付自检

- [x] `count_words.py`: `in_range=true`（18.7s），无 `long_sentences`（最长 5 词）
- [x] 复现句型 `I'm grumpy / Now I'm happy` 出现 2 次；全篇只有这 1 个句型
- [x] 反转（掉蜂蜜→舔→开心）画面可见；单集只有 1 个冲突
- [x] 分镜 5 镜，时间合计 19s = 文稿时长取整
- [x] 提示词全部含 `no text, no watermark`，画风为儿童向 `flat-vector`
- [x] 中文对照单独成块，未混入英文稿

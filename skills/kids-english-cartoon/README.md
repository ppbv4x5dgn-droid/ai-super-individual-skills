# kids-english-cartoon

给 2–7 岁英语启蒙做的**卡通动物短剧** Skill：15–20 秒一集，从选题、英文逐字稿到 5 镜分镜提示词一次走完（配音 / 配图 / 剪映草稿按需接 story-studio）。

**先说边界**：只做原创虚构动物童话，不做真人真事，也不套 story-studio 的历史叙事 / 玉玲人物风；媒体阶段复用 story-studio，没装就只交付文稿与分镜，不擅自安装。

## 三分钟上手

直接说话就行，不用背参数：

```
写一集 15 秒英语儿童动物故事，主角是小猪，怕跳过泥坑。
```

```
按第一季出系列选题，每段 15-20 秒。
```

```
把 A1 Grumpy Bear 拆成 5 镜分镜和提示词，扁平矢量卡通风。
```

技能会自动判断当前阶段：**只做你点名的阶段**（只选题不写全文 / 只写稿不生图 / 只给提示词不调用生图）。

## 四条硬规矩

1. **15–20 秒 = 30–45 个英文词**（实测样例 37 词 = 18.7s，语速 2.25 词/秒 + 句间停 0.15s）
2. **每集只教 1 个复现句型**（出现 2 次）+ 2–3 个实词；每句 ≤7 个词，CEFR Pre-A1/A1
3. 固定四段节奏：`Hook 0-3s → Problem 3-10s → Twist 10-16s → Chant 16-20s`
4. **反转必须画面可见**（掉蜂蜜 / 扯断香蕉 / 落羊背），不靠心理描写；单集只容 1 个冲突

## 校验器（词数 + 时长）

```bash
python3 scripts/count_words.py --text 'Bear is grumpy. VERY grumpy!'
# words=5 sentences=2 est=2.5s target=15-20s -> OUT OF RANGE
```

```bash
python3 scripts/count_words.py --file episode.txt --json
```

```json
{"words": 37, "sentences": 15, "est_seconds": 18.7, "max_sentence_words": 5, "long_sentences": [], "in_range": true}
```

- 词数口径：`I'm` 算 1 词，`Buzz, buzz!` 算 2 词，连字符分开各算 1；`[0-3s]` 标记不计
- 超 7 词的句子会进 `long_sentences` 提示，需拆短

## 包里有什么

| 路径 | 内容 |
|---|---|
| `SKILL.md` | 硬规格 + Step 0–5 工作流 + 输出格式 + 8 条 Gotchas |
| `scripts/count_words.py` | 词数校验与时长估算（标准库，无依赖） |
| `references/season-1-topics.md` | 第一季 12 集选题（情绪 / 朋友分享 / 自然 / 勇气 4 单元 × 3 集）+ 避免重复梗清单 |
| `references/season-2-topics.md` | 追逐反转季 12 集选题（机智脱身 / 地形反杀 / 意外帮手 × 4 集；每集 ≥3 动物、小动物反杀逃走的反转清单） |
| `references/season-1-scripts.md` | 第一季 12 集完整逐字稿 + 分镜脚本（英文稿 / 中文对照 / 句型卡 / 5 镜×12 提示词） |
| `references/season-2-scripts.md` | 第二季（追逐反转季）12 集角色对白版逐字稿 + 分镜脚本（60 镜提示词，实测 16.3–19.9s；`--dialogue` 校验） |
| `references/season-3-topics.md` | 第三季「听错啦！Oops, Misheard!」最小对立对选题（4 单元 × 3 集，sheep/sleep 等 12 组易混词） |
| `references/season-3-scripts.md` | 第三季 12 集角色对白稿 + 分镜脚本（60 镜提示词，实测 16.8–19.9s；`--dialogue` 校验） |
| `references/style-and-shot.md` | 三套儿童画风、提示词拼接公式、5 镜节奏、词数速查 |
| `references/example-episode.md` | A1 Grumpy Bear 完整样例：英文稿 + 中文对照 + 句型卡 + 5 镜提示词 |
| `references/story-studio-bridge.md` | 与 story-studio 的边界与复用规则（配音 / Coli / 剪映草稿） |

## 三套儿童画风（三选一）

| style_id | 中文 | 特点 |
|---|---|---|
| `flat-vector` | 扁平矢量卡通 | 轮廓清晰、平涂色块，小屏最易辨认（推荐默认） |
| `clay-3d` | 黏土 3D | 软糯立体、棚拍光，跨镜一致性更难 |
| `watercolor-picturebook` | 水彩绘本 | 柔和纸张纹理，适合自然科普；对比度偏低 |

**禁用** story-studio 的三套成人历史画风（`historical-realism` / `historical-comic` / `monochrome-narrative`）；提示词统一要求 `no text, no watermark`，出图后要实际查四角。

## 示例：A1 Grumpy Bear

- 18.7s · 37 词 · 句型 `I'm grumpy! → Now I'm happy!` · 5 镜
- 完整逐字稿、中文对照、分镜提示词见 `references/example-episode.md`

## 与 story-studio 的关系

本 Skill 只负责「儿童英语动物故事」的差异规则（词数、时长、结构、画风）；配音（豆包 TTS / 自备 MP3 + 本机 Coli 对齐）、配图通道与剪映草稿（`pyJianYingDraft`）复用已安装的 `story-studio`。依赖与初始化规则见 `references/story-studio-bridge.md`。

## 授权

随仓库 MIT。

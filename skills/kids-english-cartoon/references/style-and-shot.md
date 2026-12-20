# 画风、分镜与提示词（style-and-shot）

## 一、儿童向三套画风（三选一，用户没选先问）

| style_id | 中文名 | 画面关键词 | 适合题材 | 注意 |
|---|---|---|---|---|
| `flat-vector` | 扁平矢量卡通 | flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading | 全部题材（默认推荐） | 轮廓清晰、色块平涂，远看小屏也认得清 |
| `clay-3d` | 黏土 3D 风 | cute 3D clay render, soft matte clay texture, rounded chubby shapes, warm studio lighting, shallow depth of field | 情绪、朋友、勇气 | 3D 渲染慢、细节多，跨镜一致性更难 |
| `watercolor-picturebook` | 水彩绘本风 | soft watercolor children's picture book, gentle pastel palette, textured paper, loose charming strokes | 自然科普、温馨题材 | 边界柔和，小屏对比度偏低，主体要放大 |

**禁用**：story-studio 内置三套成人历史画风（`historical-realism` / `historical-comic` / `monochrome-narrative`）。

## 二、通用风格尾巴（每镜提示词强制拼接）

```
{角色描述块}, {场景}, {动作}, {画风关键词}, 9:16 vertical, kids cartoon, bright colors, no text, no watermark
```

- 角色描述块在首镜定稿后**原样复制**到每一镜（颜色、体型、服饰、年龄/尺寸），禁止改同义词。
- 生图产出后**实际看图**：四角、地面、角落检查文字/水印/多余肢体。

## 三、时长节奏模板

| 镜数 | 时间段切分 | 用途 |
|---|---|---|
| 5 镜（默认） | 0–3 / 3–8 / 8–12 / 12–15 / 15–19 | 开场 → 麻烦重复 → 反转 → 反应 → 收尾 |
| 4 镜（短版） | 0–4 / 4–9 / 9–14 / 14–19 | 无重复动作、反转更快 |

- 单镜 2–5s；每个镜头只承载一个动作或一个反应。
- 首镜（0–3s）做封面候选：主体居中偏上，右下角留给字幕区/瓢虫彩蛋。

## 四、词数 ↔ 时长速查

| 目标时长 | 目标词数 | 备注 |
|---|---|---|
| 15s | 30–36 | 4 句左右，最短版 |
| 16s | 32–37 | |
| 17s | 34–39 | |
| 18s | 36–41 | 最常用 |
| 19s | 38–43 | |
| 20s | 40–45 | 上限 |

校验命令：`python3 <技能目录>/scripts/count_words.py --file <文稿> --json`

## 五、分镜字段模板

```
| 镜号 | 时间 | 画面（角色+动作+道具） | 景别 / 表情 | 台词锚点 | 英文提示词 |
|---|---|---|---|---|---|
| S1 | 0–3s | wide: Bear stomps into clearing, flowers bend, small grey cloud over head | wide, grumpy frown | "Bear is grumpy." | ... |
```

- **景别词**：wide / medium / close-up / insert（道具特写）。
- **转场**：默认硬切（15s 不用叠化/转场特效）。
- **运镜**：简单推/拉/轻摇；如需 3D 感或剪映草稿，可沿用 story-studio 的慢推拉关键帧规则。
- **瓢虫彩蛋**：每集至少 3 镜的角落邀请它出现（不写进提示词也行，后期贴图更省）。

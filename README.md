# AI 超级个体 · Skill 合集

> 一个人要跑公众号、电商、自媒体三条线，靠的不是更努力，是把手上重复的活变成可复用的 Skill。

这里是公众号 **「AI超级个体日记」** 的排版与内容生产 Skill 开源合集。

不是提示词仓库，是**能直接跑起来的工程包**：每个目录里有规范（`SKILL.md`）、可执行脚本（`scripts/`）、HTML/CSS 骨架（`templates/`）。

---

## 包含什么

| Skill | 用途 | 适合 |
|---|---|---|
| [`gzh-warm-template`](skills/gzh-warm-template/) | 深度长文暖纸版式：暖纸底 + 陶土点缀 + 深色标题条 + 大量留白 | 观点长文、方法论沉淀、书籍/人物解读 |
| [`doubao-remote-agent`](skills/doubao-remote-agent/) | 把本机豆包 CLI 当第二个 AI 用：单次任务、管道喂料、19 个模型交叉评审 | 想让两个 AI 分工的人 |
| [`doubao-ecom-image`](skills/doubao-ecom-image/) | 电商作图全流程：主图、场景图、卖点对比图、单字改价 | 电商商家、需要批量出商品图 |
| [`doubao-media-image`](skills/doubao-media-image/) | 自媒体配图：公众号封面 2.65:1、中文信息海报、小红书贴图 | 公众号/小红书作者 |
| [`doubao-shortdrama-kit`](skills/doubao-shortdrama-kit/) | 短剧/短片前期包：剧本结构化、拍制时间轴、角色一致性、竖版封面 | 想做短片但没有团队 |
| [`kids-english-cartoon`](skills/kids-english-cartoon/) | 英语儿童卡通动物故事：15–20 秒单集、37 词英文口播稿、5 镜提示词、儿童卡通画风 | 做低龄英语启蒙短视频的人 |

> 2026-12-05 新增四个豆包 Skill：远程指挥、电商作图、自媒体配图、短剧物料。它们的共同前提是：**豆包 CLI 已装好并登录**（`doubao auth status --verify`）。

---

## 快速开始

```bash
git clone https://github.com/ppbv4x5dgn-droid/ai-super-individual-skills.git
cd ai-super-individual-skills/skills/gzh-warm-template
cat SKILL.md          # 先读规范，再动手
```

每个 Skill 的 README 里有独立的「三分钟上手」，不需要读全仓库。

---

## 这些 Skill 是怎么长出来的

不是先设计再使用，是**先用一篇真实文章把它逼出来**，再把踩过的坑写进铁律。

以暖纸版式为例：第一版做出来，本地预览完美，注入公众号编辑器后样式全丢——因为编辑器会整段剥掉 `<style>`。于是有了「逐元素内联」；接着 24 张图全部变成空占位，排查一小时发现是 URL 混进一层引号，于是有了「成对替换 + 落地前清洗」。

**规范里的每一条，都对应一次真实翻车。**

这也意味着：这些 Skill 是为「一个中文公众号作者日常写稿的完整链路」设计的，不是通用框架。如果你也走同一条路，它能省你几天；如果你的流程不一样，读 `SKILL.md` 里的思路比复制代码更有用。

---

## 关于

- 公众号：**AI超级个体日记**（AI × 电商 × 自媒体提效）
- 这些 Skill 由作者与 AI 助手共同迭代，观点与判断来自真实经营。

## License

MIT，随便用，随便改，不用署名。

# 与 story-studio 的衔接（story-studio-bridge）

本技能只负责「英语儿童卡通动物故事」的差异规则（词数、时长、四段结构、儿童画风）；音频、配图、剪映草稿这些通用阶段直接复用已安装的 story-studio。

## 先定位 story-studio

依次检查：

1. `~/.workbuddy/skills/story-studio`
2. `~/.codex/skills/story-studio`

存在则记下绝对路径作为 `<story-studio>`；不存在就告知用户"只做文稿/分镜，媒体阶段需要先装 story-studio"，**不要擅自安装或静默降级**。

## 各阶段复用哪些文件

| 本技能阶段 | 复用 story-studio 的 | 入口 |
|---|---|---|
| 配音（豆包 / 自备 MP3） | `references/doubao-voice.md`、`scripts/doubao_tts.py`、`scripts/voice_settings.py`、`scripts/check_handoff.py` | 先读 `references/setup.md` 判断是否已初始化；首次用媒体阶段会按需装 Python/Node+Coli/FFmpeg/pyJianYingDraft |
| 分镜参考 / 时间对齐 | `modules/history-image/`（本技能只用其分镜与核对流程，画风不用它的三套） | 分钟级流程以本技能 Skill 为准 |
| 配图 | 宿主图像工具（ImageGen 等）；参考图库只在用户要求"手绘参照"时按需查 | 提示词按 `references/style-and-shot.md` 拼 |
| 剪映草稿 | `modules/render-history-video/`（1080×1920、30fps、推拉关键帧、默认不上字幕、`check_handoff.py`） | 沿用它的导出脚本 |

## 差异覆盖（不要照搬 story-studio 默认值）

- 时长：story-studio 面向 1–3 分钟长口播；本技能固定 15–20 秒、37 词左右。
- 写作：不用它的 `historical-narrative` / `yuling-characterstory` DNA；用本技能的 Hook→Problem→Twist→Chant。
- 画风：不用 `historical-realism` / `historical-comic` / `monochrome-narrative`；用 `flat-vector` / `clay-3d` / `watercolor-picturebook`。
- 字幕：默认不上屏；中文对照只做家长参考。
- 配音：英文 0.9x 语速、句间停 0.15s；未确认音色不合成。

## 运行时守卫

- 配音/生图/导出都是**用钱或耗时**动作：只做用户点名的阶段；批量生图前确认张数与画风。
- 媒体阶段的任何中间产物（`narration.mp3`、`STORYBOARD.md`、`plan.json`、草稿）放在**当前项目工作目录**，不要写进技能目录。
- 找不到运行时目录 `~/.local/share/story-studio` 时，说明首次使用需初始化依赖；先集中告诉用户会装什么、要多久，再执行。

---
name: doubao-remote-agent
description: 用 WorkBuddy 远程指挥本机豆包 CLI（doubao）干活——单次任务、管道喂料、换模型交叉评审、批量生图、定时任务。当用户说「让豆包去做」「调豆包」「远程指挥豆包」「用豆包跑一下」「豆包 CLI」「doubao」，或需要在当前会话里借用豆包的多模型能力和生图能力时使用。含 stderr 日志坑、权限模式、19 个模型清单和可复制的调用封装。
agent_created: true
version: "1.0.0"
---

# 远程指挥豆包 CLI

## 定位

豆包 CLI 不是一个聊天框，是**第二个 agent**：它能读 `AGENTS.md`、跑 Bash、读写文件、调 `image_gen`/`image_edit`、还能起 cron 定时任务。

所以在 WorkBuddy 里的正确用法不是「问它问题」，而是**给它派活**：把一个边界清楚的子任务丢出去，拿回结果，自己继续干别的。

判断标准：这个子任务**不需要 WorkBuddy 的浏览器/发布链路**，且**能一句话说清验收标准** → 派给豆包。

## 零、开工前 30 秒自检

```bash
doubao --version && doubao auth status --verify
```

- 命令在 `/Users/s/.local/bin/doubao`（npm 全局包 `@bytedance/doubao-cli`）
- 登录是**扫码 OAuth**，不是 API Key；`auth status --verify` 打印「登录成功，账号已通过验证」才算数
- 返回未登录 → `doubao login --qr=small`，让用户扫码；不要试图用 API Key 绕

## 一、三种调用方式（选一个，别混）

| 场景 | 命令 |
|---|---|
| 一次性任务，要结果 | `doubao -p "任务" --output-format text --permission-mode always_allow 2>/dev/null` |
| 材料很长，走管道 | `cat 稿件.md \| doubao -p - --output-format text --permission-mode always_allow 2>/dev/null` |
| 换模型交叉评审 | 同上，加 `--model <ID>` |

封装好的：`scripts/db.sh "提示词" [工作目录]`，见下。

## 二、输出管道铁律（这一条踩过）

**`[cli-chat]` 那些 info 日志走 stderr，业务结果走 stdout。**

所以：

- ❌ `2>&1` —— 日志会把答案埋掉，看到满屏 JSON 就以为「输出不干净」
- ✅ `2>/dev/null` —— stdout 天然干净，不需要 `grep` 过滤
- JSON 模式（`--json` / `--output-format json`）stdout 只有一行，取 `.result.content`

判断有没有踩坑：输出里出现 `[cli-chat] {"level":"info"...` 就是有人加了 `2>&1`。

## 三、权限模式（不显式给会卡死）

| 模式 | 用途 |
|---|---|
| `ask_always` | 每一步都问，只适合手动交互 |
| `ask_risky` | 风险操作才问，适合人在旁边看 |
| `always_allow` | 全放行，**脚本/管道/批量必须用这个**，否则会停在确认提示上（不报错、不退出，就是不动） |

`--dangerously-bypass-approvals-and-sandbox` 只在需要它访问工作目录外时用，与 `--permission-mode` 互斥。

## 四、可用的 19 个模型

`doubao model list` 现取。分组记忆：

| 家族 | 型号 |
|---|---|
| 豆包 | 2.1 Pro（默认）/ Turbo / Lite |
| DeepSeek | V4.1 Flash / V4 Pro |
| GLM | 5.4 / 5.3 / 5.3 Flash |
| Qwen | 4 Max / 3.8 Max / 3.8 Flash |
| Kimi | K3.1 Pro（含高速版）/ K3 |
| 其他 | MiniMax M4 / Step 5 / MiMo V2.6 Pro·Flash |

交叉评审的正确姿势：**同一份稿子，换三个不同家族的模型各读一遍**，而不是同一个模型问三遍。差异来自训练数据，不来自随机性。

```bash
for m in person-glm-5-4 person-kimi-k3-1-pro-261111 person-deepseek-v4-pro-ga-260813; do
  echo "=== $m ==="
  echo "$DRAFT" | doubao -p - --model "$m" --output-format text --permission-mode always_allow 2>/dev/null
done
```

**已知限制**：模型会拒绝回答「你是哪个模型」，别指望它自报身份来验证 `--model` 是否生效。要验证就观察输出风格差异。

## 五、它自带的工具（`-p` 模式可用）

文本侧：`general_search`、`image_search`、`web.fetch`、`calculator`、`get_current_time`
文件侧：`Bash`、`Read`、`Write`、`Edit`、`Glob`、`Grep`
媒体侧：**`image_gen`、`image_edit`**（详见 `doubao-ecom-image` / `doubao-media-image`）
编排侧：`TaskCreate`/`TaskList`、`create_agent`、`computer_use_tool`、`submit_plan`

生图能力在服务端下发，本地 npm 包里 grep 不到 —— 别因为「包里没有」就判定不支持。

## 六、错误处理

| 现象 | 真因 | 处理 |
|---|---|---|
| 命令挂了不返回 | 缺 `--permission-mode always_allow` | 补上 |
| 输出全是 `[cli-chat]` | 用了 `2>&1` | 改 `2>/dev/null` |
| `auth status` 说未登录 | 会话过期 | `doubao login` 扫码 |
| 它说「我不能透露模型版本」 | 对齐策略，不是故障 | 忽略 |
| 出图很慢（50–60s） | 生图本身耗时 | 不是 bug，批量传 `request_list` 并行 |

## 七、会话与续接

- `doubao --list` 列跨目录未归档会话（`--cursor` 翻页，只支持 cursor）
- `-c` 续接当前目录最近会话，`--resume <ID>` 指定会话
- `--export <ID>` 只读导出历史为 `[{query,response}]`
- 用完记得 `doubao delete <ID> --yes`，不然会话越堆越多

## 八、批量生图（最高性价比的用法）

一次调用传 `request_list` 数组，3 张 62 秒 ≈ 单张 52 秒，**批量几乎不加时间**。

详细参数与提示词写法见 `doubao-ecom-image`、`doubao-media-image`、`doubao-shortdrama-kit` 三个 skill。

## 交付前自查

- [ ] 命令带 `2>/dev/null`，输出里无 `[cli-chat]`
- [ ] 非交互调用带 `--permission-mode always_allow`
- [ ] 生成的文件路径已确认存在（它说「已保存」不算，`ls` 一下）
- [ ] 有事实性数字的输出**逐字核对**，豆包是忠实抄写，不会替你发现数据错误

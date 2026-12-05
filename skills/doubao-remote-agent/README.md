# doubao-remote-agent

把本机的豆包 CLI 当成**第二个 AI** 用：你在这边做判断，它在后台跑腿。

## 三分钟上手

```bash
# 1. 装（需要 Node 18+）
npm install -g '@bytedance/doubao-cli' --registry=https://registry.npmjs.org/

# 2. 登录（扫码，不是 API Key）
doubao login --qr=small

# 3. 验证
doubao auth status --verify

# 4. 跑第一个任务
doubao -p "读当前目录的 README.md，用三句话总结" \
  --output-format text --permission-mode always_allow 2>/dev/null
```

## 两个必须知道的坑

**一、日志走 stderr，结果走 stdout。**

写 `2>&1` 会让几百行 `[cli-chat] {...}` 的 JSON 把答案埋掉。第一次踩这个坑的人（包括我）都会以为是「输出格式不干净」，然后去加一堆 grep——其实只要 `2>/dev/null`。

**二、不显式给权限模式，它会卡住不动。**

非交互调用必须加 `--permission-mode always_allow`。不加的话它停在那里等一个永远不会来的确认：**不报错、不退出、不超时**，和「网慢」长得一模一样。

## 它能干什么

读 `AGENTS.md`、跑 Bash、读写文件、生成图片、建定时任务。模型层面有 19 个可选（豆包 2.1 / DeepSeek V4 / GLM 5.4 / Qwen 4 / Kimi K3.1 / MiniMax M4 / Step 5 / MiMo V2.6）。

所以最有价值的用法是**交叉评审**：同一份稿子，换三个不同家族的模型各读一遍。

```bash
for m in person-glm-5-4 person-kimi-k3-1-pro-261111 person-deepseek-v4-pro-ga-260813; do
  echo "=== $m ==="
  cat draft.md | doubao -p - --model "$m" --output-format text --permission-mode always_allow 2>/dev/null
done
```

差异来自训练数据，不来自随机性。三版都同意的留下，只有一版说的看一眼，三版都没提的自己补。

## 什么该派给它，什么不该

**能一句话说清验收标准的，派给它。** 「读这个文件算环比，保留一位小数，只输出两行」——说得清。

**说不清的，自己干。** 「这篇稿子读起来有没有味道」——说不清。

## 已知限制

- 模型会拒绝回答「你是哪个模型」，别指望它自报身份来验证 `--model` 是否生效
- 它进不了浏览器，公众号后台、发布、封面裁剪这些它碰不到
- 出图单张约 50–60 秒，批量传 `request_list` 几乎不加时间

## 完整规范

见 [`SKILL.md`](SKILL.md)：三种调用方式、输出管道铁律、权限模式对照、错误处理表、会话管理。

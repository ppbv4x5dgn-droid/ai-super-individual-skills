#!/usr/bin/env bash
# db.sh —— 豆包 CLI 统一调用封装
#
# 用法：
#   db.sh "提示词"                        # 在当前目录跑
#   db.sh "提示词" /tmp/work              # 指定工作目录
#   db.sh "提示词" /tmp/work person-glm-5-4   # 指定模型
#   echo "长文" | db.sh -                 # 从 stdin 读提示词
#
# 设计要点：
#   1. 永远 2>/dev/null —— [cli-chat] 日志走 stderr，混进来会淹没结果
#   2. 永远 --permission-mode always_allow —— 否则非交互会卡在确认提示
#   3. 先校验登录，避免跑一半才发现要扫码
set -uo pipefail

PROMPT="${1:-}"
WORKDIR="${2:-.}"
MODEL="${3:-}"

if [[ -z "$PROMPT" ]]; then
  echo "用法: db.sh \"提示词\" [工作目录] [模型ID]" >&2
  exit 2
fi

if [[ "$PROMPT" == "-" ]]; then
  PROMPT="$(cat)"
fi

# 登录自检（失败直接停，别浪费一次调用）
if ! doubao auth status 2>/dev/null | grep -q "登录成功"; then
  echo "❌ 豆包未登录，先跑: doubao login --qr=small" >&2
  exit 3
fi

mkdir -p "$WORKDIR"
ARGS=(-p "$PROMPT" --output-format text --permission-mode always_allow)
[[ -n "$MODEL" ]] && ARGS+=(--model "$MODEL")

cd "$WORKDIR" || exit 4
doubao "${ARGS[@]}" 2>/dev/null

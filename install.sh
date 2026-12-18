#!/bin/sh
# 把本目录下的技能链接到各工具的用户级技能目录。重复执行没有副作用。
# Claude Code 和 Grok 读 ~/.claude/skills，Codex 读 ~/.agents/skills，Cursor 读 ~/.cursor/skills。
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
for skill in "$HERE"/*/; do
  name=$(basename "$skill")
  [ -f "$skill/SKILL.md" ] || continue
  for dir in "$HOME/.claude/skills" "$HOME/.agents/skills" "$HOME/.cursor/skills"; do
    mkdir -p "$dir"
    target="$dir/$name"
    if [ -e "$target" ] && [ ! -L "$target" ]; then
      echo "跳过 ${target}：已有同名的真实目录，请先手动处理"; continue
    fi
    ln -sfn "${skill%/}" "$target"
    echo "已链接 $target"
  done
done
if [ ! -f "$HOME/.zk/模型.md" ]; then
  echo "提示：还没有本机模型配置。需要时复制 $HERE/zk/模型.示例.md 到 ~/.zk/模型.md 再改；不配也能用，会按默认挑模型。"
fi

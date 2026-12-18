# 模型分工和派工方式

## 用哪份配置

按顺序找，找到就用：

1. 我这次消息里写的「本次模型：……」。只管这一次。
2. 项目规则文件（AGENTS.md、CLAUDE.md、.cursor/rules 等）里对模型的约定。
3. 本机配置：用户主目录下的 `.zk/模型.md`（macOS、Linux 是 `~/.zk/模型.md`，Windows 是 `%USERPROFILE%\.zk\模型.md`）。格式见本技能目录里的 `模型.示例.md`。
4. 都没有，按下面「没有配置时」。

开工检查时说出用的是哪一份、具体哪个模型和推理强度。

## 没有配置时

| 活 | 用什么 |
|---|---|
| 主控 | 当前会话 |
| 重活：钱、数据一致性、外部系统交互、数据库结构、并发、断线恢复、权限 | 当前工具里最强的模型，较高的推理强度 |
| 轻活：按验收表写测试、扫描残留引用、纯展示页面、整理文档 | 当前工具里便宜、快的模型 |
| 独立复核 | 和写代码的不是同一个模型，能换一家更好 |

不知道当前工具有哪些模型时，先列出来，按上表挑，写进开工检查让我确认。

## 规则

- 开工检查时先核实要用的模型和强度确实可用。不可用就直接告诉我，不要私自降级或换模型。
- 轻活不碰钱、不碰数据主流程、不部署、不操作外部系统。轻活交回的东西必须经主控审过才能合入。发现需要改业务逻辑的，转给重活模型做。
- 额度快用完时怎么办（等重置、换模型、用重置卡），按配置来。配置里没写就在开工检查时问我。

## 派同一家的模型：用工具自带的子会话

| 当前在 | 怎么派 | 怎么指定模型和强度 |
|---|---|---|
| Codex | `spawn_agent` | 先用 `list_agent_models` 查有哪些模型，再在 `spawn_agent` 里填 `model` 和 `reasoning_effort` |
| Claude Code | `Agent` 工具 | 填 `model`（opus、sonnet、haiku）和 `effort`（low、medium、high、xhigh、max） |
| Grok | 自带子会话 | 在 `~/.grok/config.toml` 的 `[subagents.models]` 里给每类子会话固定模型；没写的沿用主会话的模型 |
| Cursor | 自带子代理，或者在对话里切换模型 | 在 Cursor 界面里选模型 |

## 派另一家的模型：用对方的命令行

本机没装、没登录的命令行就不用，开工检查时说明。先把派单内容写进一个文件，结果写进文件。工具能在后台任务结束时通知你的（比如 Claude Code 的后台命令），就放后台，先做别的；不能通知的，就在前台跑，把超时设够。不要用 `&` 甩到后台就不管了：会话一结束，它就跟着没了。下面的模型名只是示例，换成配置里的。

```bash
# Grok：只读复核（项目里有现成的复核脚本就优先用它）
grok --prompt-file <派单> -m <模型> --effort high --permission-mode plan --cwd <副本目录> \
  --allow "Bash(git log:*)" --allow "Bash(git diff:*)" --allow "Bash(git show:*)" --allow "Bash(<测试命令>:*)" > <结果>

# Codex：写代码
codex exec -m <模型> -c model_reasoning_effort=high -C <独立工作目录> -s workspace-write -o <结果> "$(cat <派单>)"

# Codex：只读复核
codex exec -m <模型> -c model_reasoning_effort=high -C <副本目录> -s read-only -o <结果> "$(cat <派单>)"

# Claude Code：写代码（它在当前目录干活，所以先进目录）
cd <独立工作目录> && claude -p --model <模型> --effort medium --permission-mode acceptEdits "$(cat <派单>)" > <结果>

# Claude Code：只读复核
cd <副本目录> && claude -p --model <模型> --effort medium --permission-mode plan \
  --allowedTools "Bash(git log:*)" "Bash(git diff:*)" "Bash(git show:*)" "Bash(<测试命令>:*)" -- "$(cat <派单>)" > <结果>

# Cursor：需要先执行一次 cursor-agent login
cursor-agent -p --model <模型> --workspace <独立工作目录> "$(cat <派单>)" > <结果>
```

`<派单>` 和 `<结果>` 都写绝对路径。`<测试命令>` 换成项目自己的测试命令开头，比如 `python3 -m unittest`、`mvn test`。没跑过命令行派工的，先用一句简单的话试一次（比如「运行 git log -3」），确认它在无人值守时能执行命令：无人值守的会话遇到要批准的命令会直接跳过，不会等人。复核的结果直接写成 `<任务名>-复核意见-阶段N-<模型>.md`。

用命令行派工时要守的规矩：

- 只读的活，给对方一份副本：`git clone <项目目录> <副本目录>` 克隆出来的目录带提交历史，能按提交号对比，又不含没入库的口令文件；对方改了也碰不到原仓库。项目没用 Git 的，复制需要的文件，口令文件不复制。
- 写代码的活，放在独立的 worktree 或分支里。两个写代码的不能改同一批文件。合入前由主控审。
- 不能用命令行去做当前会话被权限检查拦住的事。
- 每次派工记进进度文件：派给谁、什么模型、工作目录、结果在哪。

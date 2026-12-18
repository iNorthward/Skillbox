<div align="center">

<img src="assets/skillbox.png" width="96" height="96" alt="Skillbox 背包蟹">

# Skillbox

**给 AI 编程助手的技能集**

Claude Code · Codex · Grok · Cursor

[English](README.en.md) · [安装](#安装) · [多 Agent 协作](#多-agent-协作) · [免安装试用](#免安装试用) · [指南](docs/guide.md) · [贡献](CONTRIBUTING.md) · [MIT](LICENSE)

</div>

## ZK · 重任务总控

**让一个 AI 当主控，协调多个模型，把复杂开发任务从需求讨论推进到逐项验收。**

你决定做什么、哪些地方不能动、允许用什么环境。主会话负责拆任务、派工、审查代码、组织测试和独立复核。

如果任务要跨前后端、涉及资金或数据一致性、依赖外部系统，或需要几天才能实测完，就适合用 ZK。

## 从讨论到开工

安装后，在项目里打开编程助手，直接在对话中发命令。Claude Code、Grok 和 Cursor 用 `/zk`，Codex 用 `$zk`。

| 指令 | 主会话做什么 |
| --- | --- |
| `/zk 讨论` | 只读梳理现有流程，找出容易遗漏的场景，列出方案取舍和需要你决定的问题。 |
| `/zk 定稿` | 写出给团队看的定案，以及给 AI 执行的开工单，明确范围、依赖和完成标准。 |
| `/zk 检查` | 从验收条件倒查环境、样本、权限和模型，列齐缺口和授权清单，等你确认。 |
| `/zk 开工` | 在你批准的范围内分阶段执行，持续更新进度、日志和验收表。 |

在命令后写上需求或授权范围。如果方案已经定了，可以直接从检查开始。下面是 Codex 的写法。

```text
$zk 检查 按刚才确认的方案，逐项核对验收条件。
列出缺少的环境、需要我授权的操作和模型分工。
```

## 开工后，主控怎么管

1. **拆任务，分模型。** 主控先确定接口和依赖，再把工作分给子会话。资金、并发、数据一致性等关键逻辑交给能力更强的模型。测试补充和文档整理可以交给更轻量的模型。
2. **亲自验收每一批改动。** 子会话交回代码后，主控查看差异、构建、跑测试，并在授权范围内到目标环境验证。遇到需要等待的条件，先推进其他能做的工作。
3. **每阶段安排独立复核。** 主控整理本阶段的提交范围、需求和测试证据，优先交给另一家模型复核。发现问题就修复、复测并记录处理结果。复核未完成时要明确说明。
4. **按证据交付。** 每项验收都写明环境、预期、实际结果和证据位置。已实现、已部署、实测通过分开报告。只做过模拟测试的，真机验证仍标为「未验证」。

随时发 `/zk 进度` 查看进展。想再做一次深度复核，可以在独立会话里发 `/zk 复核`。需要中途移交时用 `/zk 交接`。正常完成后主控会自行收尾。

ZK 是一套按阶段加载的 [Markdown 工作规则](zk/SKILL.md)，由你使用的助手执行。跨模型派工需要本机有可用的工具和账号。项目规则优先，同一项目同时只推进一个重任务。[查看模型分工和复核方式](docs/guide.md#模型分工)

## 安装

```sh
git clone https://github.com/iNorthward/Skillbox.git
cd Skillbox
```

在仓库根目录执行适合你系统的命令。

**macOS / Linux**

```sh
sh install.sh
```

**Windows PowerShell**

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

安装一次，各项目都能用。脚本会在用户目录创建链接，替换同名链接，跳过同名普通目录。请保留这份仓库。Windows 目录联接尚未在 Windows 真机验证。[链接位置、更新和卸载](docs/guide.md#安装与维护)

## 多 Agent 协作

**装好 ZK，打开已有项目，发这一条就能试。** 只要当前助手支持子 Agent，就可以用它自己的子会话，无需配置模型文件。Codex 用 `$zk`，Claude Code、Grok 和 Cursor 用 `/zk`。

```text
$zk 讨论 只用当前工具，派两个只读子 Agent。
A 查启动方式，B 查测试命令，两边并行。
核对后汇总结论，注明依据文件。
不改文件，不启动服务。不能派工请说明原因。
```

主会话应列出 A 和 B 各自查到了什么。在 Codex CLI 里还可以用 [`/subagents`](https://developers.openai.com/codex/subagents/) 查看子会话。要实际写文件，下面两种方式任选一种。

<details>
<summary><strong>只用 Codex，接着让两个 Agent 分工交付</strong></summary>

接着上面的对话，先发检查消息。任务是把刚才查到的内容整理成两份给新同事看的指南。

```text
$zk 检查 本次模型：只用 Codex。A 负责 docs/start.md，B 负责 docs/test.md。
两份指南都写清前提、命令、预期结果和依据。先核对文件是否已存在、能否并行，
以及能否用同厂商的另一个模型独立复核。列出缺口，等我确认。
```

确认分工和权限后，再发第二条。

```text
$zk 开工 启动 A 和 B，各自只新建分配的文件。已有文件先停下问我。
允许写本次任务记录和本地提交，不推送、不部署。
你对照项目脚本逐条检查命令，安排独立复核，标明同家复核。没跑过的命令标为未验证。
```

发 `$zk 进度` 查看两个 Agent 的实际状态和交付文件。缺少独立复核结果时，应明确报告「复核未完成」。

</details>

<details>
<summary><strong>跨厂商，Codex 主控、Claude Code 编写、Grok 复核</strong></summary>

同一个任务也可以这样分工。只试一次，直接在消息里指定角色。先在允许分享的 Git 项目里准备好 [Codex CLI](https://developers.openai.com/codex/cli/)、[Claude Code](https://code.claude.com/docs/en/quickstart) 和 [Grok Build](https://docs.grok.com/build/overview)。

在启动 Codex 的终端检查工具是否可用。需要登录时，分别用 [`codex login`](https://developers.openai.com/codex/cli/reference/)、[`claude auth login`](https://code.claude.com/docs/en/cli-reference) 或 [`grok login`](https://docs.grok.com/build/cli/reference)。

```sh
codex login status
claude auth status --text
grok models
```

在项目目录运行 `codex`，把下面这条消息发给它。

```text
$zk 检查 为当前项目写启动和测试指南，写清前提、命令、预期结果和依据。
本次模型：Codex 主控，Claude Code 写 docs/start.md，Codex 子 Agent 写 docs/test.md，
Grok 只读复核。先检查文件是否已存在，列出可用模型、权限、要分享的材料和费用，等我确认。
```

确认可以分享相应代码和材料，并接受调用费用后再开工。

```text
$zk 开工 允许本次分工所需的模型调用、隔离工作树和副本、任务记录、本地合并和提交。
只新建约定的两份指南，遇到同名文件先问我。不推送、不部署。
先让 Claude Code 和 Grok 分别执行 git log -1 --oneline，核对提交号后再派工。
合并后交给 Grok 在独立副本中对照项目脚本复核，等书面意见返回后逐项处理。
```

用 `$zk 进度` 核对各方的模型、工作目录和产出。默认在 `docs/交接/` 查看复核意见和处理结果。派工失败时，先检查主会话能否找到对应的命令行工具、登录是否有效、权限是否足够。

</details>

<details>
<summary><strong>可选 · 把常用分工保存为本机默认值</strong></summary>

用文本编辑器创建 `~/.zk/模型.md`（Windows 为 `%USERPROFILE%\.zk\模型.md`），按 UTF-8 保存。已有文件只合并需要的内容。不要写入密钥。

```markdown
# ZK 模型分工
- 主控用当前 Codex 会话，负责拆任务、合并和验收。
- 实现交给 Claude Code，使用 sonnet，推理强度 medium，在独立 Git 工作树中工作。
- 测试交给 Codex 子 Agent。
- 独立复核交给 Grok CLI，在单独的仓库副本中只读检查。
- 模型不可用或额度不足时先向我确认。
```

下次发 `$zk 检查`，让主会话说明读到了哪份配置。[模型选择](zk/models.md)按本次消息、项目规则、本机配置、默认分工的顺序决定。[查看完整模板](zk/模型.示例.md)

</details>

## 免安装试用

1. 下载 [zk-生成器.html](zk-生成器.html)，在浏览器里打开本地文件。
2. 选「讨论」和「没装技能的地方」，填入自己的需求。
3. 复制带有讨论规则的完整提示词，发给助手。也可以先保存为 Markdown 查看。

<details>
<summary>查看离线生成器截图</summary>

![生成器中选择讨论阶段，预览包含讨论规则的完整提示词](assets/generator.png)

</details>

生成器在本机拼接提示词，浏览器可能保留输入。用完可点「清空本页」。发送前请检查是否包含私密信息。

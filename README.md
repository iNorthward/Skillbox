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

一个项目只开一个主会话，由它派出多个 Agent。**用同一工具**时，直接在对话里指定分工。**跨厂商**时，主会话还需要能调用其他厂商的命令行工具。安装 ZK 只会链接技能，账号、模型和额度由各工具提供。

### 先准备一个练习项目

两个例子任选一个。准备好 [Codex CLI](https://developers.openai.com/codex/cli/)、Python 3 和 Git。在 Skillbox 之外新建空文件夹，在里面执行以下命令。演练身份只对这个新仓库生效。两种方式都想试，就分别建两个目录。

```sh
git init
git config --local user.name "ZK Demo"
git config --local user.email "zk-demo@example.invalid"
git commit --allow-empty -m "初始化 ZK 协作练习"
```

### 方式一 · 只用 Codex

在练习目录运行 `codex` 并登录。无需配置模型文件。下面两条消息分开发到**同一个对话**，不要在终端里执行。

**第一条，先检查。** 确认当前会话可以[派出子 Agent](https://developers.openai.com/codex/subagents/)，并看清谁负责哪份文件。

```text
$zk 检查 用 Python 实现 slugify(text)，去掉首尾空白，转小写，连续空白换成一个连字符。
本次模型：只用 Codex。你当主控，计划并行派两个子 Agent。
A 只写 src/slug.py。B 只写 tests/test_slug.py，从 src.slug 导入 slugify。
用 unittest 写两个测试，分别验证 "  Hello   ZK  " 变成 "hello-zk" 和空字符串保持为空。
请先确认并行名额、可用模型和权限。另选不同模型做只读复核，标明同家复核。
列出分工和缺口，等我确认。
```

**第二条，确认后开工。** 如果检查发现缺少子 Agent 能力或复核模型，先处理缺口。

```text
$zk 开工 按刚才确认的分工启动 A 和 B。仅允许在练习仓库内写实现、测试和任务记录，
运行本地测试、提交本次改动并安排只读复核。不要推送或部署。
等两边交付后，检查差异，运行 tests 目录里的两个测试，报告各自的产出和复核结论。
```

### 方式二 · Codex 主控，Claude Code 开发，Grok 复核

**1. 准备命令行工具。** 安装 [Claude Code](https://code.claude.com/docs/en/quickstart) 和 [Grok Build](https://docs.grok.com/build/overview)。在准备启动 Codex 的终端检查登录状态和模型列表。未登录时，按需运行 [`codex login`](https://developers.openai.com/codex/cli/reference/)、[`claude auth login`](https://code.claude.com/docs/en/cli-reference) 或 [`grok login`](https://docs.grok.com/build/cli/reference)。

```sh
codex login status
claude auth status --text
grok models
```

**2. 写明分工。** 只试一次可以跳过复制文件。在第 3 步的检查消息末尾加一行 `本次模型：`，再粘贴下面的分工。要长期使用，在 Skillbox 仓库根目录复制[配置模板](zk/模型.示例.md)。已有配置时跳过复制，只合并需要的规则。

macOS / Linux

```sh
mkdir -p "$HOME/.zk"
if [ ! -e "$HOME/.zk/模型.md" ]; then
  cp -n zk/模型.示例.md "$HOME/.zk/模型.md"
fi
```

Windows PowerShell

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.zk" | Out-Null
if (-not (Test-Path -LiteralPath "$HOME\.zk\模型.md")) {
    Copy-Item -LiteralPath ".\zk\模型.示例.md" -Destination "$HOME\.zk\模型.md"
}
```

打开 `~/.zk/模型.md`（Windows 为 `%USERPROFILE%\.zk\模型.md`）。首次使用时可用下面的内容替换模板，保存为 UTF-8。只写分工，不要填密钥。

```markdown
# ZK 模型分工
- 主控用当前 Codex 会话，负责派工、合并、验收和处理复核意见。
- 实现交给 Claude Code，使用 sonnet，推理强度 medium，在独立 Git 工作树中写代码。
- 测试交给 Codex 子 Agent，只写测试目录。
- 独立复核用 Grok CLI，在单独的仓库副本里只读检查已提交的改动。
- 检查时列出实际模型和推理强度。模型不可用或额度不足时先告诉我，等我决定。
```

[分工配置的优先级](zk/models.md)从高到低为本次消息、项目规则、本机配置、默认分工。

**3. 回到练习目录**，运行 `codex`，在对话里发第一条消息。

```text
$zk 检查 按模型分工配置做一次协作练习。Claude Code 在 src/slug.py 实现 slugify(text)，
去掉首尾空白，转小写，连续空白换成一个连字符。Codex 子 Agent 在 tests/test_slug.py
从 src.slug 导入 slugify，用 unittest 写两个测试，验证 "  Hello   ZK  " 变成 "hello-zk"
和空字符串保持为空。Grok 独立复核。
说明读到哪份配置、三方可用的模型和权限、要发给各方的材料和可能的费用。先不派工。
```

**4. 确认材料可以发给对应厂商，并接受本次调用费用后**，在同一对话发第二条消息。

```text
$zk 开工 只授权本次练习所需的模型调用、隔离工作树和副本、代码与测试、
任务记录、本地合并和提交。只分享练习材料，不推送、不部署。
先让 Claude Code 和 Grok 各自只读执行 git log -1 --oneline，核对初始提交号。
核对通过后按分工开发和测试。合并后跑测试，将提交范围和复核包交给 Grok，
等复核意见写回，逐项处理并复验。
```

### 怎么确认真的派出去了

- **只用 Codex** 时，在 Codex CLI 输入 [`/subagents`](https://developers.openai.com/codex/subagents/) 查看正在运行的子会话。
- **跨厂商**时，核对两条 CLI 返回的初始提交号，再看 Grok 写回的复核意见。
- 两种方式都可以发 `$zk 进度`，核对各 Agent 的模型、工作目录、状态和交付文件。进度、验收和复核记录默认放在 `docs/交接/`。

在练习仓库根目录复跑测试。Windows 可将 `python3` 换成 `py -3`。

```sh
python3 -B -m unittest discover -s tests -v
```

预期看到 `Ran 2 tests` 和 `OK`。如果是 `Ran 0 tests`，请先检查测试文件和方法是否以 `test_` 开头。

若外部工具无法执行命令，先核对主会话能否找到 CLI、登录是否有效、权限是否允许。没有独立复核结果时应报告「复核未完成」。[查看复核规则](zk/stages/develop.md#复核怎么接)

## 免安装试用

1. 下载 [zk-生成器.html](zk-生成器.html)，在浏览器里打开本地文件。
2. 选「讨论」和「没装技能的地方」，填入自己的需求。
3. 复制带有讨论规则的完整提示词，发给助手。也可以先保存为 Markdown 查看。

<details>
<summary>查看离线生成器截图</summary>

![生成器中选择讨论阶段，预览包含讨论规则的完整提示词](assets/generator.png)

</details>

生成器在本机拼接提示词，浏览器可能保留输入。用完可点「清空本页」。发送前请检查是否包含私密信息。

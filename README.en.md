<div align="center">

<img src="assets/skillbox.png" width="96" height="96" alt="Skillbox hermit crab carrying a box of skills">

# Skillbox

**Skills for AI coding assistants**

Claude Code · Codex · Grok · Cursor

[中文](README.md) · [Install](#install) · [Try it offline](#try-it-offline) · [User guide in Chinese](docs/guide.md) · [Contribute](CONTRIBUTING.md) · [MIT](LICENSE)

</div>

## ZK · Coordinating complex development tasks

**One lead agent coordinates multiple models from design through acceptance testing.**

You decide what to build, where the boundaries are and which actions to approve. The lead agent breaks down the work, delegates to other models, checks their changes, runs tests and arranges independent reviews. It delivers a record of what passed, what failed and what still needs verification.

ZK is useful when a change spans several applications, affects money or data consistency, depends on an external system, or takes days to verify.

## From a proposal to an approved plan

After installation, open your project and send a message in the assistant's chat. Claude Code, Grok and Cursor use `/zk`. Codex uses `$zk`. The skill and its commands are in Chinese. Keep the Chinese stage names when writing a request in English.

| Command | What the lead agent does |
| --- | --- |
| `/zk 讨论` | Examines current behavior, edge cases and trade-offs without changing files. Lists the decisions you need to make. |
| `/zk 定稿` | Writes a design for the team and a work order for the agent, including scope, dependencies and acceptance criteria. |
| `/zk 检查` | Checks each criterion against available environments, test data, permissions and models. Lists gaps and waits for approval. |
| `/zk 开工` | Coordinates the work within the approved scope and maintains a progress file, an execution log and an acceptance checklist. |

Add your request or approvals after the command. If you already have a plan, you can start with a readiness check. Here is an example for Codex.

```text
$zk 检查 Check each acceptance criterion in the agreed plan.
List missing resources, approvals you need and the proposed model assignments.
```

## What the lead agent does

1. **Assigns the work.** The lead identifies interfaces and dependencies before assigning tasks to subagents. Stronger models handle critical logic such as financial operations and concurrency. Lighter models can extend tests or update documentation.
2. **Checks each delivery.** The lead inspects diffs, builds the project, runs tests and verifies behavior in the approved environment. It continues with independent tasks while waiting for a prerequisite.
3. **Arranges an independent review at each stage.** A reviewer, preferably from another model provider, checks a specific commit range against the requirements and test evidence. The lead addresses findings, reruns checks and reports any outstanding review.
4. **Reports evidence for each criterion.** Each entry records the environment, expected result, observed result and evidence. Reports distinguish implementation, deployment and verified behavior. A mock test leaves the real-device check open.

Use `/zk 进度` for an update, `/zk 复核` in a separate session for an additional review, or `/zk 交接` for a mid-task handoff. The lead handles normal closeout automatically.

ZK is a set of [Markdown instructions](zk/SKILL.md) that your assistant loads by stage. Delegation depends on the tools and accounts available on your machine. Project rules take precedence. Keep one active long-running task per project. See [model selection](zk/models.md) and the [optional configuration example](zk/模型.示例.md).

## Install

```sh
git clone https://github.com/iNorthward/Skillbox.git
cd Skillbox
```

Run the command for your system from the repository root.

**macOS / Linux**

```sh
sh install.sh
```

**Windows PowerShell**

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

The installer links `zk` into the user-level skills directories under `~/.claude`, `~/.agents` and `~/.cursor`. It replaces existing links with the same name and skips ordinary directories. Keep the checkout in place. Windows junctions have yet to be tested on a Windows machine.

Update the files in place to update the linked skill. Rerun the installer if you move the checkout. To uninstall, remove only the links pointing to this checkout. [Detailed instructions in Chinese](docs/guide.md#安装与维护).

## Try it offline

1. Download [zk-生成器.html](zk-生成器.html) and open the saved file in a browser.
2. Select **讨论** (discuss) and **没装技能的地方** (no skill installed). Describe your task.
3. Use **复制** to copy the complete prompt into a chat or **保存为 Markdown** to save it as a file.

<details>
<summary>See the offline generator</summary>

![The discussion stage with a standalone prompt containing the relevant rules](assets/generator.png)

</details>

The generator builds prompts offline. The browser may store your input locally. Use **清空本页** to clear the fields. Check for private data before sending a prompt.

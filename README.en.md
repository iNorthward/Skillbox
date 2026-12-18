<div align="center">

<img src="assets/skillbox.png" width="96" height="96" alt="Skillbox hermit crab carrying a box of skills">

# Skillbox

**Skills for AI coding assistants**

Claude Code · Codex · Grok · Cursor

[中文](README.md) · [Install](#install) · [Multi-agent collaboration](#multi-agent-collaboration) · [Try it offline](#try-it-offline) · [User guide in Chinese](docs/guide.md) · [Contribute](CONTRIBUTING.md) · [MIT](LICENSE)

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

## Multi-agent collaboration

**Open an existing project and send this message.** If your assistant supports subagents, you can try them without a model configuration file. Use `$zk` in Codex or `/zk` in Claude Code, Grok and Cursor. Keep the Chinese command names.

```text
$zk 讨论 Run two read-only subagents
in parallel using only this tool.
A finds how to start the project.
B finds how to run the tests.
Check both answers and cite the files.
Don't edit files or start services.
If you can't delegate, explain why.
```

Look for two results and the lead's summary. In the Codex CLI, [`/subagents`](https://developers.openai.com/codex/subagents/) also shows active subagent threads. To write files, choose either example below.

<details>
<summary><strong>Codex only · Have two agents deliver the work</strong></summary>

Continue in the same chat. Ask the agents to turn their findings into two guides for new contributors. Send the check first.

```text
$zk 检查 本次模型：Codex only. Assign docs/start.md to A and docs/test.md to B.
Each guide should include prerequisites, commands, expected results and sources.
Check for existing files, available parallel slots and a different model from
the same provider for independent review. Report gaps and wait for approval.
```

After checking the assignments and permissions, send the second message.

```text
$zk 开工 Launch A and B. Each may create only its assigned guide. Ask before
touching existing files. I approve task records and local commits. No push or deployment.
Check each command against the project scripts, arrange independent review
and label it a same-provider review. Mark untested commands as unverified.
```

Send `$zk 进度` to see each agent's status and output files. If no independent review comes back, the lead should report the review as incomplete.

</details>

<details>
<summary><strong>Across providers · Codex leads, Claude Code writes, Grok reviews</strong></summary>

You can assign the same task across providers in one message. Start with a Git project you can share and install [Codex CLI](https://developers.openai.com/codex/cli/), [Claude Code](https://code.claude.com/docs/en/quickstart) and [Grok Build](https://docs.grok.com/build/overview).

Check the tools in the terminal where you will start Codex. Sign in as needed with [`codex login`](https://developers.openai.com/codex/cli/reference/), [`claude auth login`](https://code.claude.com/docs/en/cli-reference) or [`grok login`](https://docs.grok.com/build/cli/reference).

```sh
codex login status
claude auth status --text
grok models
```

Run `codex` in the project directory and send this message.

```text
$zk 检查 Prepare startup and testing guides for this project. Include
prerequisites, commands, expected results and sources.
本次模型：Codex leads. Claude Code writes docs/start.md. A Codex subagent writes
docs/test.md. Grok performs a read-only review. Check for existing files.
List available models, permissions, shared materials and costs. Wait for approval.
```

After confirming what you can share and what calls may cost, send this in the same chat.

```text
$zk 开工 I approve the required model calls, isolated worktrees and clones,
task records, local merges and commits. Create only the two agreed guides.
Ask if either exists. Do not push or deploy.
First have Claude Code and Grok each run git log -1 --oneline and verify
the commit IDs match. Then delegate. After merging, have Grok check the
guides against the scripts in a separate clone. Wait for and address its written findings.
```

Send `$zk 进度` to check the models, working directories and outputs. Review findings and responses go in `docs/交接/` by default. If delegation fails, check that the lead can find the CLIs, that each is signed in and that permissions allow the work.

</details>

<details>
<summary><strong>Optional · Save your preferred assignments</strong></summary>

Create `~/.zk/模型.md` (`%USERPROFILE%\.zk\模型.md` on Windows) in a text editor and save as UTF-8. If it exists, merge only the rules you need. Keep credentials out of this file.

```markdown
# ZK model assignments
- The current Codex session delegates, merges and verifies the work.
- Claude Code implements in a separate Git worktree using sonnet at medium effort.
- A Codex subagent writes tests.
- Grok CLI performs an independent read-only review on a separate clone.
- Ask me before proceeding if a model is unavailable or quota runs out.
```

At the next `$zk 检查`, ask which configuration the lead used. [Model selection](zk/models.md) checks the current message first, followed by project rules, the local file and finally defaults. [See the full template](zk/模型.示例.md).

</details>

## Try it offline

1. Download [zk-生成器.html](zk-生成器.html) and open the saved file in a browser.
2. Select **讨论** (discuss) and **没装技能的地方** (no skill installed). Describe your task.
3. Use **复制** to copy the complete prompt into a chat or **保存为 Markdown** to save it as a file.

<details>
<summary>See the offline generator</summary>

![The discussion stage with a standalone prompt containing the relevant rules](assets/generator.png)

</details>

The generator builds prompts offline. The browser may store your input locally. Use **清空本页** to clear the fields. Check for private data before sending a prompt.

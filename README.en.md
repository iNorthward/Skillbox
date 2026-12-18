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

Use one lead session per project. With **one tool**, ask the lead to delegate to its own subagents. **Across providers**, the lead also needs access to their command-line tools. Installing ZK links the skill. Each tool supplies its own models, accounts and usage limits.

### Prepare a practice repository

Choose either example. You need the [Codex CLI](https://developers.openai.com/codex/cli/), Python 3 and Git. Run these commands in a new, empty folder outside Skillbox. The demo identity applies only to this repository. Use a fresh folder for each example.

```sh
git init
git config --local user.name "ZK Demo"
git config --local user.email "zk-demo@example.invalid"
git commit --allow-empty -m "Initialize the ZK exercise"
```

### Option 1 · Codex only

Run `codex` in the practice folder and sign in. No model file is required. Send these two messages **separately in the same chat**. Keep the Chinese commands as written.

**First, check readiness.** Confirm that your session can [delegate to subagents](https://developers.openai.com/codex/subagents/) and that each has a separate assignment.

```text
$zk 检查 Implement slugify(text) in Python. Trim whitespace, lowercase the text
and replace each run of whitespace with one hyphen.
本次模型：Use Codex only. Lead the work and plan two parallel subagents.
A owns src/slug.py. B owns tests/test_slug.py, imports slugify from src.slug
and writes two unittest cases.
Test that "  Hello   ZK  " becomes "hello-zk" and an empty string stays empty.
Check concurrency, available models and permissions. Choose a different model
for read-only review and label it a same-provider review.
Report the plan and any gaps. Wait for my approval.
```

**Then start work.** Resolve any missing subagent or review capability before sending this message.

```text
$zk 开工 Launch A and B as agreed. Limit changes to the implementation, tests
and task records in the practice repository. Run local tests, commit this work
and arrange read-only review. Do not push or deploy.
When both agents finish, inspect the diff, run both tests in tests/ and report
each agent's actual output and the review findings.
```

### Option 2 · Codex leads, Claude Code implements, Grok reviews

**1. Prepare the CLIs.** Install [Claude Code](https://code.claude.com/docs/en/quickstart) and [Grok Build](https://docs.grok.com/build/overview). Check them in the terminal where you will start Codex. If needed, sign in with [`codex login`](https://developers.openai.com/codex/cli/reference/), [`claude auth login`](https://code.claude.com/docs/en/cli-reference) or [`grok login`](https://docs.grok.com/build/cli/reference).

```sh
codex login status
claude auth status --text
grok models
```

**2. Assign roles.** For a one-off run, skip the file and append the assignments below to the check message in step 3, prefixed with `本次模型：`. To keep these assignments, go to the Skillbox repository root and copy the [configuration template](zk/模型.示例.md). If you already have a configuration, skip the copy and merge just the rules you need.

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

Open `~/.zk/模型.md` (`%USERPROFILE%\.zk\模型.md` on Windows). For a new configuration, replace the template with the following Markdown and save it as UTF-8. Keep credentials out of this file.

```markdown
# ZK model assignments
- The current Codex session delegates, merges, verifies and resolves review findings.
- Claude Code implements in a separate Git worktree using sonnet at medium effort.
- A Codex subagent writes tests only in the tests directory.
- Grok CLI performs an independent read-only review on a separate clone.
- Report exact models and effort levels during the check. Ask before changing models
  if a model is unavailable or quota runs out.
```

[Assignment rules](zk/models.md) look first for `本次模型` in the current message, then project rules, then the local file, and finally defaults.

**3. Return to the practice repository.** Run `codex` and send this first message in chat.

```text
$zk 检查 Use the configured roles. Claude Code implements slugify(text) in
src/slug.py. Trim whitespace, lowercase the text and replace each run of
whitespace with one hyphen. A Codex subagent imports slugify from
src.slug and writes two unittest cases in tests/test_slug.py for
"  Hello   ZK  " becoming "hello-zk" and "" staying "".
Grok reviews independently. Report which configuration you read, available
models and permissions, what each provider will receive and potential charges.
Wait before delegating.
```

**4. Approve the run** only after checking what you can share and what calls may cost. Send this in the same chat.

```text
$zk 开工 I approve model calls, isolated worktrees and clones, code, tests,
task records, local merges and commits for this exercise only.
Share only exercise materials. Do not push or deploy.
First have Claude Code and Grok each run git log -1 --oneline read-only.
Verify both report the initial commit before assigning implementation and tests.
After merging, run the tests and send Grok the commit range and review packet.
Wait for written findings, address them and retest.
```

### Verify the delegation

- **Codex only.** Use [`/subagents`](https://developers.openai.com/codex/subagents/) in the Codex CLI to inspect running subagent threads.
- **Across providers.** Compare the initial commit IDs returned by the two CLIs and look for Grok’s written review.
- In either setup, send `$zk 进度` to check each agent’s model, working directory, status and deliverables. Progress, acceptance records and review notes go in `docs/交接/` by default.

Rerun the tests from the practice repository root. On Windows, you can replace `python3` with `py -3`.

```sh
python3 -B -m unittest discover -s tests -v
```

Expect `Ran 2 tests` and `OK`. If you see `Ran 0 tests`, check that the test file and test method names start with `test_`.

If an external tool cannot run a command, check the lead's CLI path, login and permissions. A missing independent review must be reported as incomplete. [Review rules](zk/stages/develop.md#复核怎么接)

## Try it offline

1. Download [zk-生成器.html](zk-生成器.html) and open the saved file in a browser.
2. Select **讨论** (discuss) and **没装技能的地方** (no skill installed). Describe your task.
3. Use **复制** to copy the complete prompt into a chat or **保存为 Markdown** to save it as a file.

<details>
<summary>See the offline generator</summary>

![The discussion stage with a standalone prompt containing the relevant rules](assets/generator.png)

</details>

The generator builds prompts offline. The browser may store your input locally. Use **清空本页** to clear the fields. Check for private data before sending a prompt.

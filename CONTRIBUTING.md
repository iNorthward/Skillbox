# 参与 Skillbox

[首页](README.md) · [使用指南](docs/guide.md)

欢迎提交真实使用中遇到的问题。最有帮助的例子是一条能复现问题的命令，加上你期待的结果和实际看到的结果。

## 报告问题

- 写明系统、助手、版本，以及使用的是安装后的短命令还是离线生成的完整提示词。
- 说明卡在哪个阶段。涉及交接时，保留进度文件的状态和关键几行即可。
- 用虚构的任务名、路径和样本替换真实数据。不要公开密钥、内部地址、客户资料或整段私人对话。

## 找到要改的地方

| 改动 | 源文件 |
| --- | --- |
| 调用方式、通用规则 | [zk/SKILL.md](zk/SKILL.md)、[Codex 配置](zk/agents/openai.yaml) |
| 阶段行为 | [zk/stages/](zk/stages/) |
| 模型选择和分工 | [zk/models.md](zk/models.md)、[模型.示例.md](zk/模型.示例.md) |
| 离线生成器的页面、字段和阶段组合 | [build-page.py](build-page.py) |
| 项目标志 | [背包蟹](assets/skillbox.png)，中英文首页和离线生成器共用 |
| 用户级安装 | [install.sh](install.sh)、[install.ps1](install.ps1) |

## 验证改动

改了技能正文、阶段卡、模型规则、图标或生成器源码后，在仓库根目录用 Python 3 重新生成离线页面。只需要标准库。

```sh
python3 build-page.py
git diff --check
```

把生成的 [zk-生成器.html](zk-生成器.html) 和源文件一起提交。请直接改源文件，手工修改 HTML 会在下一次构建时丢失。

打开生成的页面，在「检查」里填一句「按开工单逐项核对验收条件」。切换工具，核对以下结果。

| 选择 | 应看到的内容 |
| --- | --- |
| Claude / Grok / Cursor | 首行是 `/zk 检查`，下一行是你的补充 |
| Codex | 首行是 `$zk 检查`，补充内容保留 |
| 没装技能的地方 | 输出包含通用规则、检查卡和本次补充 |

再把 HTML 单独放到空目录，断网打开，检查图标、复制和保存。页面外观有变化时，记得更新两份 README 共用的[生成器截图](assets/generator.png)。

改安装脚本时，用临时用户目录或容器测试首次安装、重复运行、同名链接和普通目录。请保留 PowerShell 脚本的 UTF-8 BOM。

## 提交改动

一次尽量解决一个问题。说明改动前后有什么差别、在哪些环境验证过、还有哪些没验证。命令或用户可见的行为发生变化时，同步更新 [中文首页](README.md)、[English README](README.en.md) 和相关指南。

## Contributing in English

Issues and pull requests in English are welcome. Include a minimal example with private details removed, the expected and actual results, and the systems you tested. Edit the Markdown source or `build-page.py` and run `python3 build-page.py` when the bundled content or icon changes. Include the rebuilt HTML and check both command prefixes and the standalone prompt.

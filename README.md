# Codex Workflow Kit

一套中文 Codex 工作流，包含一份全局工作规范、8 个可单独使用的技能和 2 个本地 Python 工具。适用于需要跨步骤执行、保存个人偏好或验收交付物的任务。

**试用示例** · “检查这份月报的源表与导出文件，核对总数，能修复的先修复，列出复测结果和未验证项。”

## 快速开始

**准备好 Codex 和 [Python 3.9+](https://www.python.org/downloads/)**，使用默认配置目录 `~/.codex`。无需安装第三方 Python 库或填写额外的 API Key。

1. 下载 ZIP，完整解压。不要在压缩包里直接运行。
2. Mac 双击 `Install.command`，Windows 双击 `Install.cmd`，Linux 在解压目录执行 `sh Install.command`。
3. 查看安装摘要，在 Codex 新会话发送下方示例。若同名配置有差异，安装器会保留原文件。

启动脚本未经签名。若系统拦截，请先检查源码，确认可信后使用下面的命令行方式。Windows 可用 `py -3` 替代 `python3`。Windows 启动器尚未在实机验证。

### 可选的命令行安装

```bash
python3 manage.py install --dry-run
python3 manage.py install
```

打开新的 Codex 会话，输入 `$task-planning 帮我把月报制作拆成可验收的步骤，先不改文件`。也可以直接描述需求，实际技能选择取决于客户端和任务。

- 已有 `~/.codex/AGENTS.md` 或同名技能目录会整体跳过。已有全局配置时，可对照 [工作规范](AGENTS.md) 手动合并需要的规则。
- 只想安装技能时运行 `python3 manage.py install --skills-only`。
- 安装器固定使用 `~/.codex`，自定义配置目录请手动复制所需文件。脚本不会启动后台服务。

## 技能与用法

| 技能 | 可以这样说 |
| --- | --- |
| [task-planning](skills/task-planning/SKILL.md) | 给我一份迁移计划，列出依赖和验收条件 |
| [autonomous-execution](skills/autonomous-execution/SKILL.md) | 先核实已完成的步骤，再接着做剩余部分 |
| [long-term-memory](skills/long-term-memory/SKILL.md) | 记住，以后做幻灯片默认用 16:9 |
| [tool-selector](skills/tool-selector/SKILL.md) | 判断该用哪个工具读取这张飞书表格 |
| [web-development](skills/web-development/SKILL.md) | 用示例数据做一个可筛选的销售仪表板 |
| [error-recovery](skills/error-recovery/SKILL.md) | 复现构建失败，修好后重跑原测试 |
| [self-verification](skills/self-verification/SKILL.md) | 按原始需求验收，标出无法验证的项目 |
| [artifact-delivery](skills/artifact-delivery/SKILL.md) | 整理源稿和导出件，检查附件与引用 |

技能提供执行指引。浏览器、第三方服务和项目测试环境需另行配置。可直接复用 [任务计划](skills/task-planning/plan.md) 和 [验收记录](skills/self-verification/checks.md)。

## 本地工具与隐私

偏好库在首次保存时创建，位置为 `~/.codex/personal-workflow/preferences.sqlite3`。跨项目共享，未加密。只保存适合长期沿用的非敏感偏好。脚本本身不联网，读取的偏好可能进入模型上下文。

```bash
python3 skills/long-term-memory/scripts/preferences.py list
python3 skills/long-term-memory/scripts/preferences.py get slides
python3 skills/self-verification/scripts/check_files.py ./result.json
```

文件初检只用于可信本地文件，检查存在性、非空、JSON 解析、ZIP 校验及常见 Office 文件的主要 XML。仍需单独检查业务数据和排版。

## 卸载与更新

Mac 双击 `Uninstall.command`，Windows 双击 `Uninstall.cmd`，Linux 执行 `sh Uninstall.command`。也可用以下命令。

```bash
python3 manage.py uninstall --dry-run
python3 manage.py uninstall
```

安装清单保存在 `~/.codex/codex-workflow-kit.json`。卸载仅处理本安装器登记的文件，保留内容有改动的组件、额外文件和偏好库。手动复制的旧版本不受管理。更新前先用旧版本卸载，再安装新版，跳过的组件请自行对比合并。

## 开发与测试

```bash
python3 -m unittest discover -s tests -v
```

测试使用临时用户目录，覆盖安装与卸载、配置保护、偏好管理和文件检查。仓库附带 GitHub Actions 测试配置。

独立整理的社区项目，未附带第三方系统提示词、会话日志、账号凭证或模型服务。

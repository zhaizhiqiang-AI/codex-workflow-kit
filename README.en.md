<p align="center"><img src="assets/cover.png" width="100%" alt="Codex Workflow Kit — Plan, Build, Verify"></p>

<p align="center"><a href="README.md">简体中文</a> · English　 /　 <a href="#quick-start">Quick start</a> · <a href="#skill-directory">Skills</a></p>

<p align="center">
  <a href="https://github.com/zhaizhiqiang-AI/codex-workflow-kit/releases/download/v0.1.0/codex-workflow-kit-v0.1.0.zip"><img src="assets/download.svg" alt="Download ZIP v0.1.0" width="218"></a>
</p>

**Eight Chinese-language skills for Codex, from planning to handoff.** Keep formatting preferences between sessions, break work into verifiable steps and check deliverables before sharing. The two local utilities use only the Python standard library.

## Quick start

Install Codex and [Python 3.9+](https://www.python.org/downloads/) with SQLite support. The installer targets the default `~/.codex` directory.

1. [Download v0.1.0](https://github.com/zhaizhiqiang-AI/codex-workflow-kit/releases/download/v0.1.0/codex-workflow-kit-v0.1.0.zip) and extract the entire ZIP.
2. On macOS open `Install.command`, on Windows open `Install.cmd`, or on Linux run `sh Install.command`. Launchers are unsigned. Windows double-click behavior has not been manually verified.
3. Start a new Codex session and try `$task-planning Plan my monthly report. List required data and acceptance checks. Do not edit files yet.`

For a preview, run `python3 manage.py install --dry-run`. Use `python3 manage.py install --skills-only` to skip the global rules. Existing rules and same-name skill folders are left untouched. With a custom Codex home, manually copy only the files you want.

## See preferences in action

![Saving, reading and forgetting a slide ratio](assets/memory.gif)

The demo replays output from the Python utility in [long-term-memory](skills/long-term-memory). Say “Remember that I use 16:9 slides” and check the preference in a new session. The database at `~/.codex/personal-workflow/preferences.sqlite3` is local, unencrypted and shared across projects. Retrieved preferences may enter model context. Keep secrets out.

## Skill directory

| Skill | What to try |
| --- | --- |
| [task-planning](skills/task-planning/SKILL.md) | Identify dependencies and define pass criteria. |
| [autonomous-execution](skills/autonomous-execution/SKILL.md) | Inspect existing results before resuming work. |
| [long-term-memory](skills/long-term-memory/SKILL.md) | Save, update or forget a recurring preference. |
| [tool-selector](skills/tool-selector/SKILL.md) | Choose an available tool for a specific task. |
| [web-development](skills/web-development/SKILL.md) | Map a web app’s main flow and verify it. |
| [error-recovery](skills/error-recovery/SKILL.md) | Reproduce a failure, fix it and retest. |
| [self-verification](skills/self-verification/SKILL.md) | Check trusted local files and list unverified requirements. |
| [artifact-delivery](skills/artifact-delivery/SKILL.md) | Package source files and exports with working links. |

Skills guide Codex during active sessions. They provide no model service, background scheduling or third-party access. The file checker tests structure, not business logic or visual layout.

## Removal and testing

Run `python3 manage.py uninstall --dry-run` to preview, then `python3 manage.py uninstall` to remove registered components. Modified components, existing files and the preference database are retained. On Windows use `py -3` in place of `python3`.

Run `python3 -m unittest discover -s tests -v` from the repository root. Tests use temporary user directories.

[MIT license](LICENSE) · [Contributing](CONTRIBUTING.md) · [Brand assets](assets/README.md)

"""Install or remove the bundled files without replacing personal settings."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def digest(data):
    return hashlib.sha256(data).hexdigest()


SKILLS = {
    "artifact-delivery": (),
    "autonomous-execution": (),
    "error-recovery": (),
    "long-term-memory": ("scripts/preferences.py",),
    "self-verification": ("checks.md", "scripts/check_files.py"),
    "task-planning": ("plan.md",),
    "tool-selector": (),
    "web-development": (),
}


def bundle(skills_only):
    if not skills_only:
        yield Path("AGENTS.md"), [Path("AGENTS.md")]
    for name, extras in SKILLS.items():
        folder = Path("skills") / name
        yield folder, [folder / file for file in ("SKILL.md", *extras)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "uninstall"])
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skills-only", action="store_true")
    args = parser.parse_args()
    home = Path.home() / ".codex"
    if os.environ.get("CODEX_HOME") and Path(os.environ["CODEX_HOME"]).expanduser().resolve() != home.resolve():
        parser.error("检测到自定义 CODEX_HOME。请按 README 手动安装，默认目录未修改。")
    groups = list(bundle(args.skills_only))
    if args.action == "install" and any(
            not (ROOT / rel).is_file() for _, files in groups for rel in files):
        parser.error("文件不完整，请先把整个压缩包解压到同一目录。")
    print("目标目录", home)
    if not home.exists() and args.action == "install":
        print("未发现默认配置目录。请确认已安装 Codex，首次启动后再打开新会话。")
    count = 0
    receipt = home / "codex-workflow-kit.json"
    if receipt.is_symlink() or (home / "skills").is_symlink():
        parser.error("检测到符号链接，请手动管理安装位置")
    state = json.loads(receipt.read_text(encoding="utf-8")) if receipt.exists() else {}
    before = state.copy()
    for group, files in groups:
        base = home / group
        if args.action == "install":
            if base.exists() or base.is_symlink():
                same = not base.is_symlink() and all(
                    (home / rel).is_file() and digest((home / rel).read_bytes()) == digest((ROOT / rel).read_bytes())
                    for rel in files)
                print("已有相同版本" if same else "保留已有配置，未覆盖", base)
                continue
            count += 1
            print("安装", base)
            if args.dry_run:
                continue
            for rel in files:
                data = (ROOT / rel).read_bytes()
                target = home / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as stream:
                    stream.write(data)
                state[rel.as_posix()] = digest(data)
        else:
            owned = [rel for rel in files if rel.as_posix() in state]
            if not owned:
                continue
            def changed(rel):
                target = home / rel
                if any((home / part).is_symlink() for part in (rel, *rel.parents)):
                    return True
                return target.exists() and (
                    not target.is_file() or digest(target.read_bytes()) != state[rel.as_posix()])
            if any(changed(rel) for rel in owned):
                print("保留有修改的组件", base)
                continue
            count += 1
            print("卸载", base)
            if args.dry_run:
                continue
            for rel in owned:
                target = home / rel
                target.unlink(missing_ok=True)
                del state[rel.as_posix()]
                parent = target.parent
                while parent != home and parent != home / "skills":
                    if not parent.is_dir() or any(parent.iterdir()):
                        break
                    parent.rmdir()
                    parent = parent.parent
    if before != state:
        if state:
            receipt.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        else:
            receipt.unlink()


    if args.dry_run:
        print(f"预览结束，预计处理 {count} 个组件，未写入。")
    elif args.action == "install":
        print(f"检查完成，新增 {count} 个组件。上方标为保留的配置仍按原版本运行。")
        print("请在 Codex 新会话中试用：$task-planning 帮我安排一次周报制作，只给计划。")
    else:
        print(f"已处理 {count} 个登记组件。手动安装的文件及偏好库保持原样。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(f"操作未完成，请检查目录权限与安装清单。{exc}")

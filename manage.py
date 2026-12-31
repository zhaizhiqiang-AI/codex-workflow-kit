"""Install or remove the bundled files without replacing personal settings."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def digest(data):
    return hashlib.sha256(data).hexdigest()


def bundle(skills_only):
    if not skills_only:
        yield Path("AGENTS.md"), [Path("AGENTS.md")]
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        files = sorted(p.relative_to(ROOT) for p in skill.parent.rglob("*")
                       if p.is_file() and p.suffix in {".py", ".md"})
        yield skill.parent.relative_to(ROOT), files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "uninstall"])
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skills-only", action="store_true")
    args = parser.parse_args()
    home = Path.home() / ".codex"
    receipt = home / "codex-workflow-kit.json"
    if receipt.is_symlink() or (home / "skills").is_symlink():
        parser.error("检测到符号链接，请手动管理安装位置")
    state = json.loads(receipt.read_text(encoding="utf-8")) if receipt.exists() else {}
    before = state.copy()
    for group, files in bundle(args.skills_only):
        base = home / group
        if args.action == "install":
            if base.exists() or base.is_symlink():
                print("跳过已有路径", base)
                continue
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


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Install the local Connoisseurship skill into one project or personal skill folder."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "removing-ai-slop"
MANIFEST = ".connoisseurship-files.json"
# Discovery roots for (project, personal) installs.
HOSTS = {
    "codex": (".agents", ".agents"),
    "claude": (".claude", ".claude"),
    "gemini": (".gemini", ".gemini"),
    "copilot": (".github", ".copilot"),
}


def checked(path):
    """Do not follow links or junctions below the selected root."""
    if path.is_symlink() or path.resolve() != path:
        raise ValueError(f"Linked path, refusing to install at {path}")
    return path


def package(root):
    paths = ["SKILL.md", "LICENSE", "tools/slopgate.py", "tools/grade.py",
             "docs/PROFILES.md", "docs/GRADING.md", "docs/SCORING.md",
             ".slopgate.json.example"]
    for folder in ("chapters", "references"):
        pages = sorted(checked(root / folder).glob("*.md"))
        if not pages:
            raise ValueError(f"No Markdown in {folder}")
        paths.extend(f"{folder}/{page.name}" for page in pages)
    files = {name: checked(root / name).read_bytes() for name in paths}
    header = files["SKILL.md"].decode("utf-8").splitlines()
    if header[:2] != ["---", f"name: {NAME}"]:
        raise ValueError(f"Expected a skill named {NAME} in SKILL.md")
    for path in re.findall(r"\]\(([^):#]+)(?:#[^)]*)?\)", files["SKILL.md"].decode("utf-8")):
        if path not in files:
            raise ValueError(f"Missing skill reference {path}")
    hashes = {name: hashlib.sha256(content).hexdigest() for name, content in files.items()}
    files[MANIFEST] = (json.dumps(hashes, indent=2, sort_keys=True) + "\n").encode()
    return files


def changed_files(dest, files):
    receipt = checked(dest / MANIFEST)
    if not receipt.is_file():
        raise ValueError(f"Unmanaged skill at {dest}. Move it aside before installing.")
    previous = json.loads(receipt.read_text(encoding="utf-8"))
    if not isinstance(previous, dict) or "SKILL.md" not in previous:
        raise ValueError(f"Invalid receipt at {receipt}")
    if previous.keys() - files.keys():
        raise ValueError("Package layout changed. Move the old skill aside, then install again.")
    changes = []
    for name, content in files.items():
        path = checked(dest / name)
        if not path.exists():
            if name in previous:
                raise ValueError(f"Locally removed file at {path}. Restore it before updating.")
        else:
            current = path.read_bytes()
            if current == content:
                continue
            if name != MANIFEST and hashlib.sha256(current).hexdigest() != previous.get(name):
                raise ValueError(f"Local changes at {path}. Save or restore them before updating.")
        changes.append(name)
    return changes


def install(host, project, dry_run=False, update=False):
    root = (project if project is not None else Path.home()).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"Expected a directory at {root}")
    base = HOSTS[host][1 if project is None else 0]
    dest = checked(root / base / "skills" / NAME)
    files = package(ROOT)
    fresh = not dest.exists()
    changes = list(files) if fresh else changed_files(dest, files)
    if not changes:
        return f"Already current at {dest}"
    if not fresh and not update:
        raise ValueError(f"Installed version differs at {dest}. Preview with --update --dry-run.")
    if dry_run:
        action = "install" if fresh else "update"
        return f"Would {action} at {dest}\n" + "\n".join(f"  {name}" for name in changes)

    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as staging:
        staged = Path(staging) / "bundle"
        for name in changes:
            path = staged / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(files[name])
        if fresh:
            staged.rename(dest)
        else:
            # Write the receipt last. A retry accepts files already on the new version.
            for name in changes:
                path = checked(dest / name)
                path.parent.mkdir(parents=True, exist_ok=True)
                (staged / name).replace(path)
    return f"{'Installed' if fresh else 'Updated'} {dest}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=sorted(HOSTS))
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, help="existing project root")
    scope.add_argument("--user", action="store_true", help="install for your user account")
    parser.add_argument("--dry-run", action="store_true", help="preview paths without writing")
    parser.add_argument("--update", action="store_true", help="refresh a locally unmodified copy")
    args = parser.parse_args(argv)
    try:
        print(install(args.host, args.project, args.dry_run, args.update))
    except (OSError, RuntimeError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

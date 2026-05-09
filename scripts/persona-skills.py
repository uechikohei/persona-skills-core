#!/usr/bin/env python3
"""Manage Persona Skills reference blocks in agent runtime Markdown files."""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import difflib
import re
import shutil
import subprocess
import sys
from pathlib import Path


START_MARKER = "<!-- persona-skills:start -->"
END_MARKER = "<!-- persona-skills:end -->"
DEFAULT_VERSION = "unreleased"
UNKNOWN_COMMIT = "unknown"


@dataclasses.dataclass(frozen=True)
class Target:
    name: str
    label: str
    path: Path


@dataclasses.dataclass(frozen=True)
class BlockMetadata:
    repo_root: Path
    version: str
    commit: str


@dataclasses.dataclass(frozen=True)
class OperationResult:
    target: Target
    action: str
    changed: bool
    dry_run: bool
    backup_path: Path | None = None
    error: str | None = None


class MarkerError(ValueError):
    """Raised when the managed marker block is malformed."""


def run_git(repo_root: Path, args: list[str]) -> str | None:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=repo_root,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip() or None


def detect_repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def resolve_path(value: str | Path) -> Path:
    return Path(value).expanduser().resolve(strict=False)


def resolve_targets(args: argparse.Namespace) -> list[Target]:
    home = resolve_path(args.home) if args.home else Path.home()

    codex_path = (
        resolve_path(args.codex_path)
        if args.codex_path
        else home / ".codex" / "AGENTS.md"
    )
    claude_path = (
        resolve_path(args.claude_path)
        if args.claude_path
        else home / ".claude" / "CLAUDE.md"
    )

    all_targets = {
        "codex": Target("codex", "Codex", codex_path),
        "claude": Target("claude", "Claude Code", claude_path),
    }

    if args.target == "all":
        return [all_targets["codex"], all_targets["claude"]]
    return [all_targets[args.target]]


def get_metadata(repo_root: Path, version_override: str | None = None) -> BlockMetadata:
    repo_root = resolve_path(repo_root)
    version = version_override or run_git(repo_root, ["describe", "--tags", "--exact-match", "HEAD"])
    commit = run_git(repo_root, ["rev-parse", "--short", "HEAD"]) or UNKNOWN_COMMIT

    dirty = run_git(repo_root, ["status", "--porcelain"])
    if dirty and commit != UNKNOWN_COMMIT:
        commit = f"{commit}-dirty"

    return BlockMetadata(
        repo_root=repo_root,
        version=version or DEFAULT_VERSION,
        commit=commit,
    )


def render_block(metadata: BlockMetadata) -> str:
    repo_root = metadata.repo_root
    return "\n".join(
        [
            START_MARKER,
            "# Persona Skills",
            "",
            "This agent can use Persona Skills from:",
            f"`{repo_root}`",
            "",
            f"- version: `{metadata.version}`",
            f"- commit: `{metadata.commit}`",
            f"- skills index: `{repo_root / 'skills' / 'README.md'}`",
            f"- personas index: `{repo_root / 'personas' / 'README.md'}`",
            f"- persona teams: `{repo_root / 'personas' / 'teams'}`",
            f"- persona environments: `{repo_root / 'personas' / 'environments'}`",
            f"- workflows index: `{repo_root / 'workflows' / 'README.md'}`",
            f"- tools index: `{repo_root / 'tools' / 'README.md'}`",
            "",
            "When a task mentions Persona Skills, product engineering review,",
            "technical writing, project advisory, persona review, writing team,",
            "or reusable persona-driven workflows, inspect the relevant Persona",
            "Skills index before proceeding.",
            END_MARKER,
            "",
        ]
    )


def find_managed_block(content: str) -> tuple[int, int] | None:
    start_count = content.count(START_MARKER)
    end_count = content.count(END_MARKER)

    if start_count == 0 and end_count == 0:
        return None
    if start_count != 1 or end_count != 1:
        raise MarkerError(
            f"expected exactly one {START_MARKER!r} and one {END_MARKER!r}"
        )

    start = content.find(START_MARKER)
    end = content.find(END_MARKER)
    if end < start:
        raise MarkerError(f"{END_MARKER!r} appears before {START_MARKER!r}")

    end += len(END_MARKER)
    if content[end : end + 1] == "\n":
        end += 1
    return start, end


def install_block(content: str, block: str) -> str:
    span = find_managed_block(content)
    if span is not None:
        start, end = span
        return content[:start] + block + content[end:]

    if not content:
        return block

    if not content.endswith("\n"):
        content += "\n"
    if content.strip():
        content += "\n"
    return content + block


def uninstall_block(content: str) -> str:
    span = find_managed_block(content)
    if span is None:
        return content

    start, end = span
    before = content[:start].rstrip()
    after = content[end:].lstrip("\n")

    if before and after:
        return f"{before}\n\n{after}"
    if before:
        return f"{before}\n"
    return after


def extract_block(content: str) -> str | None:
    span = find_managed_block(content)
    if span is None:
        return None
    start, end = span
    return content[start:end]


def parse_block_value(block: str, key: str) -> str | None:
    pattern = re.compile(rf"^- {re.escape(key)}: `([^`]+)`$", re.MULTILINE)
    match = pattern.search(block)
    return match.group(1) if match else None


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def backup_file(path: Path) -> Path | None:
    if not path.exists():
        return None

    timestamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup_path = path.with_name(f"{path.name}.bak-{timestamp}")
    counter = 1
    while backup_path.exists():
        backup_path = path.with_name(f"{path.name}.bak-{timestamp}.{counter}")
        counter += 1

    shutil.copy2(path, backup_path)
    return backup_path


def write_text(path: Path, content: str) -> Path | None:
    path.parent.mkdir(parents=True, exist_ok=True)
    backup_path = backup_file(path)
    path.write_text(content, encoding="utf-8")
    return backup_path


def render_diff(path: Path, before: str, after: str) -> str:
    diff = difflib.unified_diff(
        before.splitlines(),
        after.splitlines(),
        fromfile=f"{path} (before)",
        tofile=f"{path} (after)",
        lineterm="",
    )
    return "\n".join(diff)


def print_operation_result(result: OperationResult) -> None:
    prefix = "[dry-run] " if result.dry_run else ""
    if result.error:
        print(f"{result.target.name}: error: {result.error}", file=sys.stderr)
        return

    changed_text = "changed" if result.changed else "unchanged"
    print(
        f"{result.target.name}: {prefix}{result.action}; {changed_text}: "
        f"{result.target.path}"
    )
    if result.backup_path:
        print(f"{result.target.name}: backup: {result.backup_path}")


def apply_to_targets(
    targets: list[Target],
    transform,
    action: str,
    dry_run: bool,
    show_diff: bool,
) -> int:
    exit_code = 0

    for target in targets:
        try:
            before = read_text(target.path)
            after = transform(before)
        except (OSError, UnicodeDecodeError, MarkerError) as exc:
            print_operation_result(
                OperationResult(
                    target=target,
                    action=action,
                    changed=False,
                    dry_run=dry_run,
                    error=str(exc),
                )
            )
            exit_code = 1
            continue

        changed = before != after
        backup_path = None
        if changed and not dry_run:
            try:
                backup_path = write_text(target.path, after)
            except OSError as exc:
                print_operation_result(
                    OperationResult(
                        target=target,
                        action=action,
                        changed=False,
                        dry_run=dry_run,
                        error=str(exc),
                    )
                )
                exit_code = 1
                continue

        print_operation_result(
            OperationResult(
                target=target,
                action=action,
                changed=changed,
                dry_run=dry_run,
                backup_path=backup_path,
            )
        )

        if changed and dry_run and show_diff:
            diff = render_diff(target.path, before, after)
            if diff:
                print(diff)

    return exit_code


def command_status(args: argparse.Namespace) -> int:
    exit_code = 0
    for target in resolve_targets(args):
        print(f"{target.name}: {target.label}")
        print(f"  path: {target.path}")
        print(f"  file: {'exists' if target.path.exists() else 'missing'}")

        try:
            content = read_text(target.path)
            block = extract_block(content)
        except (OSError, UnicodeDecodeError, MarkerError) as exc:
            print(f"  persona-skills block: malformed ({exc})")
            exit_code = 1
            continue

        if block is None:
            print("  persona-skills block: absent")
            continue

        print("  persona-skills block: present")
        print(f"  version: {parse_block_value(block, 'version') or 'unknown'}")
        print(f"  commit: {parse_block_value(block, 'commit') or 'unknown'}")
    return exit_code


def command_install(args: argparse.Namespace) -> int:
    metadata = get_metadata(resolve_path(args.repo_root), args.version)
    block = render_block(metadata)
    return apply_to_targets(
        targets=resolve_targets(args),
        transform=lambda content: install_block(content, block),
        action="install reference block",
        dry_run=args.dry_run,
        show_diff=not args.no_diff,
    )


def command_refresh(args: argparse.Namespace, action: str) -> int:
    metadata = get_metadata(resolve_path(args.repo_root), args.version)
    block = render_block(metadata)
    return apply_to_targets(
        targets=resolve_targets(args),
        transform=lambda content: install_block(content, block),
        action=action,
        dry_run=args.dry_run,
        show_diff=not args.no_diff,
    )


def command_uninstall(args: argparse.Namespace) -> int:
    return apply_to_targets(
        targets=resolve_targets(args),
        transform=uninstall_block,
        action="uninstall reference block",
        dry_run=args.dry_run,
        show_diff=not args.no_diff,
    )


def command_update(args: argparse.Namespace) -> int:
    print(
        "update: local-only mode; GitHub tag fetch and package upgrade are not "
        "implemented yet."
    )
    return command_refresh(args, "update reference block")


def add_target_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--target",
        choices=["all", "codex", "claude"],
        default="all",
        help="runtime target to inspect or change",
    )
    parser.add_argument(
        "--home",
        help="home directory used for default target paths",
    )
    parser.add_argument(
        "--codex-path",
        help="override Codex AGENTS.md target path",
    )
    parser.add_argument(
        "--claude-path",
        help="override Claude Code CLAUDE.md target path",
    )


def add_write_arguments(
    parser: argparse.ArgumentParser,
    *,
    include_version: bool = False,
) -> None:
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--dry-run",
        dest="dry_run",
        action="store_true",
        help="preview changes without writing files (default)",
    )
    mode.add_argument(
        "--apply",
        dest="dry_run",
        action="store_false",
        help="write changes and create backups when needed",
    )
    parser.set_defaults(dry_run=True)
    parser.add_argument(
        "--no-diff",
        action="store_true",
        help="suppress unified diff output in dry-run mode",
    )
    if include_version:
        parser.add_argument(
            "--version",
            help="override rendered Persona Skills version in the managed block",
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="persona-skills",
        description="Install, update, uninstall, and inspect Persona Skills references.",
    )
    parser.add_argument(
        "--repo-root",
        default=str(detect_repo_root()),
        help="Persona Skills repository root used in rendered reference blocks",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    status = subparsers.add_parser("status", help="show target reference status")
    add_target_arguments(status)
    status.set_defaults(func=command_status)

    install = subparsers.add_parser(
        "install",
        help="insert or update the Persona Skills reference block",
    )
    add_target_arguments(install)
    add_write_arguments(install, include_version=True)
    install.set_defaults(func=command_install)

    uninstall = subparsers.add_parser(
        "uninstall",
        help="remove only the Persona Skills managed reference block",
    )
    add_target_arguments(uninstall)
    add_write_arguments(uninstall)
    uninstall.set_defaults(func=command_uninstall)

    update = subparsers.add_parser(
        "update",
        help="refresh the managed block metadata (network fetch is future work)",
    )
    add_target_arguments(update)
    add_write_arguments(update, include_version=True)
    update.set_defaults(func=command_update)

    upgrade = subparsers.add_parser(
        "upgrade",
        help="alias for update",
    )
    add_target_arguments(upgrade)
    add_write_arguments(upgrade, include_version=True)
    upgrade.set_defaults(func=command_update)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

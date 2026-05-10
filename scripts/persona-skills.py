#!/usr/bin/env python3
"""Manage Persona Skills reference blocks in agent runtime Markdown files."""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


START_MARKER = "<!-- persona-skills:start -->"
END_MARKER = "<!-- persona-skills:end -->"
DEFAULT_VERSION = "unreleased"
UNKNOWN_COMMIT = "unknown"
CODEX_PLUGIN_NAME = "persona-skills"
CODEX_PLUGIN_MARKETPLACE_NAME = "persona-skills-local"
CODEX_PLUGIN_MARKETPLACE_DISPLAY_NAME = "Persona Skills Local"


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


@dataclasses.dataclass(frozen=True)
class SkillLinkResult:
    name: str
    source: Path
    destination: Path
    action: str
    changed: bool
    dry_run: bool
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


def discover_skill_dirs(repo_root: Path) -> list[Path]:
    skills_root = repo_root / "skills"
    if not skills_root.exists():
        return []
    return sorted(
        path
        for path in skills_root.iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    )


def require_codex_plugin_manifest(repo_root: Path) -> Path:
    manifest = repo_root / ".codex-plugin" / "plugin.json"
    if not manifest.is_file():
        raise FileNotFoundError(f"missing Codex plugin manifest: {manifest}")
    return manifest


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


def print_skill_link_result(result: SkillLinkResult) -> None:
    prefix = "[dry-run] " if result.dry_run else ""
    if result.error:
        print(
            f"{result.name}: error: {result.error}: {result.destination}",
            file=sys.stderr,
        )
        return

    changed_text = "changed" if result.changed else "unchanged"
    print(
        f"{result.name}: {prefix}{result.action}; {changed_text}: "
        f"{result.destination} -> {result.source}"
    )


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


def resolve_codex_skills_path(args: argparse.Namespace) -> Path:
    if args.codex_skills_path:
        return resolve_path(args.codex_skills_path)
    home = resolve_path(args.home) if args.home else Path.home()
    return home / ".codex" / "skills"


def resolve_claude_skills_path(args: argparse.Namespace) -> Path:
    if args.claude_skills_path:
        return resolve_path(args.claude_skills_path)
    home = resolve_path(args.home) if args.home else Path.home()
    return home / ".claude" / "skills"


def link_points_to(destination: Path, source: Path) -> bool:
    if not destination.is_symlink():
        return False
    try:
        return destination.resolve(strict=False) == source.resolve(strict=False)
    except OSError:
        return False


def command_install_codex_skills(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    destination_root = resolve_codex_skills_path(args)
    skill_dirs = discover_skill_dirs(repo_root)

    if not skill_dirs:
        print(f"codex-skills: no skills found under {repo_root / 'skills'}")
        return 1

    exit_code = 0
    if not args.dry_run:
        destination_root.mkdir(parents=True, exist_ok=True)

    for source in skill_dirs:
        destination = destination_root / source.name
        result = install_skill_symlink(source, destination, args.dry_run)
        print_skill_link_result(result)
        if result.error:
            exit_code = 1

    return exit_code


def install_skill_symlink(
    source: Path,
    destination: Path,
    dry_run: bool,
    action: str = "install Codex skill symlink",
) -> SkillLinkResult:
    if link_points_to(destination, source):
        return SkillLinkResult(
            name=source.name,
            source=source,
            destination=destination,
            action=action,
            changed=False,
            dry_run=dry_run,
        )

    if destination.exists() or destination.is_symlink():
        return SkillLinkResult(
            name=source.name,
            source=source,
            destination=destination,
            action=action,
            changed=False,
            dry_run=dry_run,
            error="destination already exists and is not managed by this repo",
        )

    if not dry_run:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.symlink_to(source, target_is_directory=True)

    return SkillLinkResult(
        name=source.name,
        source=source,
        destination=destination,
        action=action,
        changed=True,
        dry_run=dry_run,
    )


def command_uninstall_codex_skills(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    destination_root = resolve_codex_skills_path(args)
    skill_dirs = discover_skill_dirs(repo_root)

    exit_code = 0
    for source in skill_dirs:
        destination = destination_root / source.name
        result = uninstall_skill_symlink(source, destination, args.dry_run)
        print_skill_link_result(result)
        if result.error:
            exit_code = 1

    return exit_code


def uninstall_skill_symlink(
    source: Path,
    destination: Path,
    dry_run: bool,
    action: str = "uninstall Codex skill symlink",
) -> SkillLinkResult:
    if link_points_to(destination, source):
        if not dry_run:
            destination.unlink()
        return SkillLinkResult(
            name=source.name,
            source=source,
            destination=destination,
            action=action,
            changed=True,
            dry_run=dry_run,
        )

    if not destination.exists() and not destination.is_symlink():
        return SkillLinkResult(
            name=source.name,
            source=source,
            destination=destination,
            action=action,
            changed=False,
            dry_run=dry_run,
        )

    return SkillLinkResult(
        name=source.name,
        source=source,
        destination=destination,
        action=action,
        changed=False,
        dry_run=dry_run,
        error="destination exists but is not a symlink to this repo",
    )


def command_codex_skills_status(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    destination_root = resolve_codex_skills_path(args)
    skill_dirs = discover_skill_dirs(repo_root)
    exit_code = 0

    print(f"codex skills path: {destination_root}")
    for source in skill_dirs:
        destination = destination_root / source.name
        if link_points_to(destination, source):
            status = "linked"
        elif destination.exists() or destination.is_symlink():
            status = "conflict"
            exit_code = 1
        else:
            status = "absent"
        print(f"  {source.name}: {status}")
    return exit_code


def command_install_claude_skills(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    destination_root = resolve_claude_skills_path(args)
    skill_dirs = discover_skill_dirs(repo_root)

    if not skill_dirs:
        print(f"claude-skills: no skills found under {repo_root / 'skills'}")
        return 1

    exit_code = 0
    if not args.dry_run:
        destination_root.mkdir(parents=True, exist_ok=True)

    for source in skill_dirs:
        destination = destination_root / source.name
        result = install_skill_symlink(
            source,
            destination,
            args.dry_run,
            action="install Claude Code skill symlink",
        )
        print_skill_link_result(result)
        if result.error:
            exit_code = 1

    return exit_code


def command_uninstall_claude_skills(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    destination_root = resolve_claude_skills_path(args)
    skill_dirs = discover_skill_dirs(repo_root)

    exit_code = 0
    for source in skill_dirs:
        destination = destination_root / source.name
        result = uninstall_skill_symlink(
            source,
            destination,
            args.dry_run,
            action="uninstall Claude Code skill symlink",
        )
        print_skill_link_result(result)
        if result.error:
            exit_code = 1

    return exit_code


def command_claude_skills_status(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    destination_root = resolve_claude_skills_path(args)
    skill_dirs = discover_skill_dirs(repo_root)
    exit_code = 0

    print(f"claude skills path: {destination_root}")
    for source in skill_dirs:
        destination = destination_root / source.name
        if link_points_to(destination, source):
            status = "linked"
        elif destination.exists() or destination.is_symlink():
            status = "conflict"
            exit_code = 1
        else:
            status = "absent"
        print(f"  {source.name}: {status}")
    return exit_code


def resolve_codex_plugin_paths(args: argparse.Namespace) -> dict[str, Path]:
    home = resolve_path(args.home) if args.home else Path.home()
    marketplace_root = (
        resolve_path(args.marketplace_root) if args.marketplace_root else home
    )
    plugin_path = (
        resolve_path(args.codex_plugin_path)
        if args.codex_plugin_path
        else home / ".codex" / "plugins" / CODEX_PLUGIN_NAME
    )
    plugin_cache_path = (
        resolve_path(args.codex_plugin_cache_path)
        if args.codex_plugin_cache_path
        else home
        / ".codex"
        / "plugins"
        / "cache"
        / CODEX_PLUGIN_MARKETPLACE_NAME
        / CODEX_PLUGIN_NAME
        / "local"
    )
    marketplace_path = (
        resolve_path(args.marketplace_path)
        if args.marketplace_path
        else marketplace_root / ".agents" / "plugins" / "marketplace.json"
    )
    codex_config_path = (
        resolve_path(args.codex_config_path)
        if args.codex_config_path
        else home / ".codex" / "config.toml"
    )
    return {
        "home": home,
        "marketplace_root": marketplace_root,
        "plugin_path": plugin_path,
        "plugin_cache_path": plugin_cache_path,
        "marketplace_path": marketplace_path,
        "codex_config_path": codex_config_path,
    }


def marketplace_relative_path(path: Path, marketplace_root: Path) -> str:
    path_abs = Path(os.path.abspath(path))
    root_abs = Path(os.path.abspath(marketplace_root))
    try:
        relative = path_abs.relative_to(root_abs)
    except ValueError as exc:
        raise ValueError(
            f"plugin path must be under marketplace root: {path} not under "
            f"{marketplace_root}"
        ) from exc
    return f"./{relative.as_posix()}"


def load_json_object(path: Path) -> dict:
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"expected JSON object: {path}")
    return data


def render_json(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def update_marketplace_data(
    data: dict,
    plugin_relative_path: str,
    install_policy: str,
) -> tuple[dict, str]:
    updated = dict(data)
    marketplace_name = str(updated.get("name") or CODEX_PLUGIN_MARKETPLACE_NAME)
    updated["name"] = marketplace_name
    interface = updated.get("interface")
    if not isinstance(interface, dict):
        interface = {}
    interface.setdefault("displayName", CODEX_PLUGIN_MARKETPLACE_DISPLAY_NAME)
    updated["interface"] = interface

    plugins = updated.get("plugins")
    if plugins is None:
        plugins = []
    if not isinstance(plugins, list):
        raise ValueError("marketplace plugins must be a list")

    entry = {
        "name": CODEX_PLUGIN_NAME,
        "source": {
            "source": "local",
            "path": plugin_relative_path,
        },
        "policy": {
            "installation": install_policy,
            "authentication": "ON_INSTALL",
        },
        "category": "Coding",
    }

    replaced = False
    next_plugins = []
    for existing in plugins:
        if isinstance(existing, dict) and existing.get("name") == CODEX_PLUGIN_NAME:
            next_plugins.append(entry)
            replaced = True
        else:
            next_plugins.append(existing)
    if not replaced:
        next_plugins.append(entry)
    updated["plugins"] = next_plugins
    return updated, marketplace_name


def remove_marketplace_entry(data: dict) -> tuple[dict, str]:
    updated = dict(data)
    marketplace_name = str(updated.get("name") or CODEX_PLUGIN_MARKETPLACE_NAME)
    plugins = updated.get("plugins")
    if isinstance(plugins, list):
        updated["plugins"] = [
            plugin
            for plugin in plugins
            if not (
                isinstance(plugin, dict)
                and plugin.get("name") == CODEX_PLUGIN_NAME
            )
        ]
    return updated, marketplace_name


def quote_toml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def upsert_toml_table(content: str, header: str, body_lines: list[str]) -> str:
    table = f"{header}\n" + "\n".join(body_lines) + "\n\n"
    pattern = re.compile(
        rf"(?ms)^{re.escape(header)}\n.*?(?=^\[|\Z)"
    )
    if pattern.search(content):
        return pattern.sub(table, content)

    if content and not content.endswith("\n"):
        content += "\n"
    if content.strip() and not content.endswith("\n\n"):
        content += "\n"
    return content + table


def remove_toml_table(content: str, header: str) -> str:
    pattern = re.compile(
        rf"(?ms)^({re.escape(header)}\n.*?)(?=^\[|\Z)"
    )
    next_content = pattern.sub("", content)
    return re.sub(r"\n{3,}", "\n\n", next_content).lstrip("\n")


def config_has_table(content: str, header: str) -> bool:
    return re.search(rf"(?m)^{re.escape(header)}$", content) is not None


def install_codex_plugin_config(
    config_path: Path,
    marketplace_name: str,
    marketplace_root: Path,
    dry_run: bool,
) -> bool:
    before = read_text(config_path)
    marketplace_header = f"[marketplaces.{marketplace_name}]"
    plugin_header = f'[plugins."{CODEX_PLUGIN_NAME}@{marketplace_name}"]'
    after = upsert_toml_table(
        before,
        marketplace_header,
        [
            'source_type = "local"',
            f"source = {quote_toml_string(str(marketplace_root))}",
        ],
    )
    after = upsert_toml_table(after, plugin_header, ["enabled = true"])
    changed = before != after
    if changed and not dry_run:
        write_text(config_path, after)
    return changed


def uninstall_codex_plugin_config(
    config_path: Path,
    marketplace_name: str,
    dry_run: bool,
) -> bool:
    before = read_text(config_path)
    after = remove_toml_table(
        remove_toml_table(
            before,
            f'[plugins."{CODEX_PLUGIN_NAME}@{marketplace_name}"]',
        ),
        f"[marketplaces.{marketplace_name}]",
    )
    changed = before != after
    if changed and not dry_run:
        write_text(config_path, after)
    return changed


def print_changed(label: str, changed: bool, dry_run: bool, path: Path) -> None:
    prefix = "[dry-run] " if dry_run else ""
    changed_text = "changed" if changed else "unchanged"
    print(f"{label}: {prefix}{changed_text}: {path}")


def command_install_codex_plugin(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    try:
        require_codex_plugin_manifest(repo_root)
    except FileNotFoundError as exc:
        print(f"codex-plugin: error: {exc}", file=sys.stderr)
        return 1

    paths = resolve_codex_plugin_paths(args)
    install_policy = (
        "AVAILABLE" if args.available_only else "INSTALLED_BY_DEFAULT"
    )
    exit_code = 0

    plugin_result = install_skill_symlink(
        repo_root,
        paths["plugin_path"],
        args.dry_run,
        action="install Codex plugin symlink",
    )
    print_skill_link_result(
        dataclasses.replace(plugin_result, name=CODEX_PLUGIN_NAME)
    )
    if plugin_result.error:
        exit_code = 1

    cache_result = install_skill_symlink(
        repo_root,
        paths["plugin_cache_path"],
        args.dry_run,
        action="install Codex plugin cache symlink",
    )
    print_skill_link_result(
        dataclasses.replace(cache_result, name=f"{CODEX_PLUGIN_NAME}-cache")
    )
    if cache_result.error:
        exit_code = 1

    try:
        plugin_relative_path = marketplace_relative_path(
            paths["plugin_path"],
            paths["marketplace_root"],
        )
        before_data = load_json_object(paths["marketplace_path"])
        after_data, marketplace_name = update_marketplace_data(
            before_data,
            plugin_relative_path,
            install_policy,
        )
        before = render_json(before_data) if before_data else ""
        after = render_json(after_data)
        changed = before != after
        if changed and not args.dry_run:
            paths["marketplace_path"].parent.mkdir(parents=True, exist_ok=True)
            paths["marketplace_path"].write_text(after, encoding="utf-8")
        print_changed(
            "codex-plugin marketplace",
            changed,
            args.dry_run,
            paths["marketplace_path"],
        )

        config_changed = install_codex_plugin_config(
            paths["codex_config_path"],
            marketplace_name,
            paths["marketplace_root"],
            args.dry_run,
        )
        print_changed(
            "codex-plugin config",
            config_changed,
            args.dry_run,
            paths["codex_config_path"],
        )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"codex-plugin: error: {exc}", file=sys.stderr)
        exit_code = 1

    return exit_code


def command_uninstall_codex_plugin(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    paths = resolve_codex_plugin_paths(args)
    exit_code = 0

    plugin_result = uninstall_skill_symlink(
        repo_root,
        paths["plugin_path"],
        args.dry_run,
        action="uninstall Codex plugin symlink",
    )
    print_skill_link_result(
        dataclasses.replace(plugin_result, name=CODEX_PLUGIN_NAME)
    )
    if plugin_result.error:
        exit_code = 1

    cache_result = uninstall_skill_symlink(
        repo_root,
        paths["plugin_cache_path"],
        args.dry_run,
        action="uninstall Codex plugin cache symlink",
    )
    print_skill_link_result(
        dataclasses.replace(cache_result, name=f"{CODEX_PLUGIN_NAME}-cache")
    )
    if cache_result.error:
        exit_code = 1

    try:
        before_data = load_json_object(paths["marketplace_path"])
        after_data, marketplace_name = remove_marketplace_entry(before_data)
        before = render_json(before_data) if before_data else ""
        after = render_json(after_data) if after_data else ""
        changed = before != after
        if changed and not args.dry_run:
            paths["marketplace_path"].parent.mkdir(parents=True, exist_ok=True)
            paths["marketplace_path"].write_text(after, encoding="utf-8")
        print_changed(
            "codex-plugin marketplace",
            changed,
            args.dry_run,
            paths["marketplace_path"],
        )

        config_changed = uninstall_codex_plugin_config(
            paths["codex_config_path"],
            marketplace_name,
            args.dry_run,
        )
        print_changed(
            "codex-plugin config",
            config_changed,
            args.dry_run,
            paths["codex_config_path"],
        )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"codex-plugin: error: {exc}", file=sys.stderr)
        exit_code = 1

    return exit_code


def command_codex_plugin_status(args: argparse.Namespace) -> int:
    repo_root = resolve_path(args.repo_root)
    paths = resolve_codex_plugin_paths(args)
    exit_code = 0

    manifest = repo_root / ".codex-plugin" / "plugin.json"
    print(f"codex plugin name: {CODEX_PLUGIN_NAME}")
    print(f"  manifest: {'present' if manifest.is_file() else 'missing'}")

    for label, path in [
        ("plugin symlink", paths["plugin_path"]),
        ("plugin cache symlink", paths["plugin_cache_path"]),
    ]:
        if link_points_to(path, repo_root):
            status = "linked"
        elif path.exists() or path.is_symlink():
            status = "conflict"
            exit_code = 1
        else:
            status = "absent"
        print(f"  {label}: {status}: {path}")

    try:
        data = load_json_object(paths["marketplace_path"])
        marketplace_name = str(data.get("name") or CODEX_PLUGIN_MARKETPLACE_NAME)
        plugins = data.get("plugins") if isinstance(data, dict) else []
        has_entry = any(
            isinstance(plugin, dict) and plugin.get("name") == CODEX_PLUGIN_NAME
            for plugin in plugins
        ) if isinstance(plugins, list) else False
        print(
            f"  marketplace entry: {'present' if has_entry else 'absent'}: "
            f"{paths['marketplace_path']}"
        )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        marketplace_name = CODEX_PLUGIN_MARKETPLACE_NAME
        print(f"  marketplace entry: malformed ({exc}): {paths['marketplace_path']}")
        exit_code = 1

    try:
        config = read_text(paths["codex_config_path"])
        marketplace_header = f"[marketplaces.{marketplace_name}]"
        plugin_header = f'[plugins."{CODEX_PLUGIN_NAME}@{marketplace_name}"]'
        print(
            "  config marketplace: "
            f"{'present' if config_has_table(config, marketplace_header) else 'absent'}: "
            f"{paths['codex_config_path']}"
        )
        print(
            "  config plugin: "
            f"{'enabled' if config_has_table(config, plugin_header) else 'absent'}: "
            f"{paths['codex_config_path']}"
        )
    except (OSError, UnicodeDecodeError) as exc:
        print(f"  config: malformed ({exc}): {paths['codex_config_path']}")
        exit_code = 1

    return exit_code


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


def add_codex_skill_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--home",
        help="home directory used for default Codex skills path",
    )
    parser.add_argument(
        "--codex-skills-path",
        help="override Codex skills directory path",
    )


def add_claude_skill_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--home",
        help="home directory used for default Claude Code skills path",
    )
    parser.add_argument(
        "--claude-skills-path",
        help="override Claude Code skills directory path",
    )


def add_codex_plugin_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--home",
        help="home directory used for default Codex plugin paths",
    )
    parser.add_argument(
        "--marketplace-root",
        help="marketplace root directory; defaults to home",
    )
    parser.add_argument(
        "--marketplace-path",
        help="override marketplace JSON path",
    )
    parser.add_argument(
        "--codex-plugin-path",
        help="override Codex local plugin symlink path",
    )
    parser.add_argument(
        "--codex-plugin-cache-path",
        help="override Codex installed plugin cache symlink path",
    )
    parser.add_argument(
        "--codex-config-path",
        help="override Codex config.toml path",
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

    codex_status = subparsers.add_parser(
        "codex-skills-status",
        help="show native Codex skill symlink status",
    )
    add_codex_skill_arguments(codex_status)
    codex_status.set_defaults(func=command_codex_skills_status)

    codex_install = subparsers.add_parser(
        "install-codex-skills",
        help="symlink repo skills into the native Codex skills directory",
    )
    add_codex_skill_arguments(codex_install)
    add_write_arguments(codex_install)
    codex_install.set_defaults(func=command_install_codex_skills)

    codex_uninstall = subparsers.add_parser(
        "uninstall-codex-skills",
        help="remove native Codex skill symlinks created from this repo",
    )
    add_codex_skill_arguments(codex_uninstall)
    add_write_arguments(codex_uninstall)
    codex_uninstall.set_defaults(func=command_uninstall_codex_skills)

    claude_status = subparsers.add_parser(
        "claude-skills-status",
        help="show native Claude Code skill symlink status",
    )
    add_claude_skill_arguments(claude_status)
    claude_status.set_defaults(func=command_claude_skills_status)

    claude_install = subparsers.add_parser(
        "install-claude-skills",
        help="symlink repo skills into the native Claude Code skills directory",
    )
    add_claude_skill_arguments(claude_install)
    add_write_arguments(claude_install)
    claude_install.set_defaults(func=command_install_claude_skills)

    claude_uninstall = subparsers.add_parser(
        "uninstall-claude-skills",
        help="remove native Claude Code skill symlinks created from this repo",
    )
    add_claude_skill_arguments(claude_uninstall)
    add_write_arguments(claude_uninstall)
    claude_uninstall.set_defaults(func=command_uninstall_claude_skills)

    codex_plugin_status = subparsers.add_parser(
        "codex-plugin-status",
        help="show Codex plugin marketplace and cache status",
    )
    add_codex_plugin_arguments(codex_plugin_status)
    codex_plugin_status.set_defaults(func=command_codex_plugin_status)

    codex_plugin_install = subparsers.add_parser(
        "install-codex-plugin",
        help="set up Persona Skills as a Codex local plugin",
    )
    add_codex_plugin_arguments(codex_plugin_install)
    add_write_arguments(codex_plugin_install)
    codex_plugin_install.add_argument(
        "--available-only",
        action="store_true",
        help="register marketplace entry as AVAILABLE instead of INSTALLED_BY_DEFAULT",
    )
    codex_plugin_install.set_defaults(func=command_install_codex_plugin)

    codex_plugin_uninstall = subparsers.add_parser(
        "uninstall-codex-plugin",
        help="remove Codex plugin setup created from this repo",
    )
    add_codex_plugin_arguments(codex_plugin_uninstall)
    add_write_arguments(codex_plugin_uninstall)
    codex_plugin_uninstall.set_defaults(func=command_uninstall_codex_plugin)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

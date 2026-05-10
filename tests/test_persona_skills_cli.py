from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "persona-skills.py"


class PersonaSkillsCliTests(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--repo-root", str(REPO_ROOT), *args],
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )

    def test_status_reports_absent_for_missing_fixture_targets(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            result = self.run_cli(
                "status",
                "--codex-path",
                str(root / "codex" / "AGENTS.md"),
                "--claude-path",
                str(root / "claude" / "CLAUDE.md"),
            )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("persona-skills block: absent", result.stdout)

    def test_install_apply_is_idempotent_and_preserves_existing_content(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "AGENTS.md"
            target.write_text("# Existing\n\nKeep this.\n", encoding="utf-8")

            first = self.run_cli(
                "install",
                "--apply",
                "--target",
                "codex",
                "--codex-path",
                str(target),
            )
            backups_after_first = sorted(target.parent.glob("AGENTS.md.bak-*"))
            second = self.run_cli(
                "install",
                "--apply",
                "--target",
                "codex",
                "--codex-path",
                str(target),
            )
            backups_after_second = sorted(target.parent.glob("AGENTS.md.bak-*"))

            content = target.read_text(encoding="utf-8")

        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertIn("# Existing", content)
        self.assertIn("Keep this.", content)
        self.assertEqual(content.count("<!-- persona-skills:start -->"), 1)
        self.assertIn("persona teams:", content)
        self.assertIn("persona environments:", content)
        self.assertIn("tools index:", content)
        self.assertNotIn("references index:", content)
        self.assertNotIn("local knowledge routing:", content)
        self.assertIn("unchanged", second.stdout)
        self.assertEqual(len(backups_after_first), 1)
        self.assertEqual(backups_after_second, backups_after_first)

    def test_uninstall_removes_only_managed_block(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "CLAUDE.md"
            install = self.run_cli(
                "install",
                "--apply",
                "--target",
                "claude",
                "--claude-path",
                str(target),
            )
            target.write_text(
                target.read_text(encoding="utf-8") + "\n# User Section\n",
                encoding="utf-8",
            )

            uninstall = self.run_cli(
                "uninstall",
                "--apply",
                "--target",
                "claude",
                "--claude-path",
                str(target),
            )
            content = target.read_text(encoding="utf-8")

        self.assertEqual(install.returncode, 0, install.stderr)
        self.assertEqual(uninstall.returncode, 0, uninstall.stderr)
        self.assertNotIn("<!-- persona-skills:start -->", content)
        self.assertIn("# User Section", content)

    def test_malformed_marker_returns_error_without_writing(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "AGENTS.md"
            original = "before\n<!-- persona-skills:start -->\nmissing end\n"
            target.write_text(original, encoding="utf-8")

            result = self.run_cli(
                "install",
                "--apply",
                "--target",
                "codex",
                "--codex-path",
                str(target),
            )
            content = target.read_text(encoding="utf-8")

        self.assertEqual(result.returncode, 1)
        self.assertEqual(content, original)
        self.assertIn("error", result.stderr)

    def test_install_codex_skills_dry_run_does_not_write_symlinks(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target_root = Path(tmpdir) / "skills"

            result = self.run_cli(
                "install-codex-skills",
                "--dry-run",
                "--codex-skills-path",
                str(target_root),
            )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("technical-writing", result.stdout)
        self.assertIn("[dry-run] install Codex skill symlink", result.stdout)
        self.assertFalse((target_root / "technical-writing").exists())

    def test_install_codex_skills_apply_is_idempotent_and_uninstall_removes_links(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target_root = Path(tmpdir) / "skills"
            technical_writing = target_root / "technical-writing"
            expected_source = REPO_ROOT / "skills" / "technical-writing"

            install = self.run_cli(
                "install-codex-skills",
                "--apply",
                "--codex-skills-path",
                str(target_root),
            )
            installed_is_symlink = technical_writing.is_symlink()
            installed_target = technical_writing.resolve(strict=False)
            reinstall = self.run_cli(
                "install-codex-skills",
                "--apply",
                "--codex-skills-path",
                str(target_root),
            )
            status = self.run_cli(
                "codex-skills-status",
                "--codex-skills-path",
                str(target_root),
            )
            uninstall = self.run_cli(
                "uninstall-codex-skills",
                "--apply",
                "--codex-skills-path",
                str(target_root),
            )
            uninstalled_exists = technical_writing.exists()

        self.assertEqual(install.returncode, 0, install.stderr)
        self.assertEqual(reinstall.returncode, 0, reinstall.stderr)
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertEqual(uninstall.returncode, 0, uninstall.stderr)
        self.assertIn("unchanged", reinstall.stdout)
        self.assertIn("technical-writing: linked", status.stdout)
        self.assertTrue(installed_is_symlink)
        self.assertEqual(
            installed_target,
            expected_source.resolve(strict=False),
        )
        self.assertFalse(uninstalled_exists)

    def test_install_codex_skills_refuses_existing_unmanaged_destination(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target_root = Path(tmpdir) / "skills"
            conflict = target_root / "technical-writing"
            conflict.mkdir(parents=True)

            result = self.run_cli(
                "install-codex-skills",
                "--apply",
                "--codex-skills-path",
                str(target_root),
            )

        self.assertEqual(result.returncode, 1)
        self.assertIn("error", result.stderr)
        self.assertIn("destination already exists", result.stderr)

    def test_install_claude_skills_dry_run_does_not_write_symlinks(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target_root = Path(tmpdir) / "skills"

            result = self.run_cli(
                "install-claude-skills",
                "--dry-run",
                "--claude-skills-path",
                str(target_root),
            )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("technical-writing", result.stdout)
        self.assertIn("[dry-run] install Claude Code skill symlink", result.stdout)
        self.assertFalse((target_root / "technical-writing").exists())

    def test_install_claude_skills_apply_is_idempotent_and_uninstall_removes_links(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target_root = Path(tmpdir) / "skills"
            technical_writing = target_root / "technical-writing"
            expected_source = REPO_ROOT / "skills" / "technical-writing"

            install = self.run_cli(
                "install-claude-skills",
                "--apply",
                "--claude-skills-path",
                str(target_root),
            )
            installed_is_symlink = technical_writing.is_symlink()
            installed_target = technical_writing.resolve(strict=False)
            reinstall = self.run_cli(
                "install-claude-skills",
                "--apply",
                "--claude-skills-path",
                str(target_root),
            )
            status = self.run_cli(
                "claude-skills-status",
                "--claude-skills-path",
                str(target_root),
            )
            uninstall = self.run_cli(
                "uninstall-claude-skills",
                "--apply",
                "--claude-skills-path",
                str(target_root),
            )
            uninstalled_exists = technical_writing.exists()

        self.assertEqual(install.returncode, 0, install.stderr)
        self.assertEqual(reinstall.returncode, 0, reinstall.stderr)
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertEqual(uninstall.returncode, 0, uninstall.stderr)
        self.assertIn("unchanged", reinstall.stdout)
        self.assertIn("technical-writing: linked", status.stdout)
        self.assertTrue(installed_is_symlink)
        self.assertEqual(
            installed_target,
            expected_source.resolve(strict=False),
        )
        self.assertFalse(uninstalled_exists)

    def test_install_claude_skills_refuses_existing_unmanaged_destination(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target_root = Path(tmpdir) / "skills"
            conflict = target_root / "technical-writing"
            conflict.mkdir(parents=True)

            result = self.run_cli(
                "install-claude-skills",
                "--apply",
                "--claude-skills-path",
                str(target_root),
            )

        self.assertEqual(result.returncode, 1)
        self.assertIn("error", result.stderr)
        self.assertIn("destination already exists", result.stderr)

    def test_install_codex_plugin_dry_run_does_not_write(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            home = Path(tmpdir)

            result = self.run_cli(
                "install-codex-plugin",
                "--dry-run",
                "--home",
                str(home),
            )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("[dry-run] install Codex plugin symlink", result.stdout)
        self.assertIn("codex-plugin marketplace: [dry-run] changed", result.stdout)
        self.assertFalse((home / ".codex" / "plugins" / "persona-skills").exists())
        self.assertFalse((home / ".agents" / "plugins" / "marketplace.json").exists())

    def test_install_codex_plugin_apply_is_idempotent_and_status_reports_setup(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            home = Path(tmpdir)
            plugin_link = home / ".codex" / "plugins" / "persona-skills"
            cache_link = (
                home
                / ".codex"
                / "plugins"
                / "cache"
                / "persona-skills-local"
                / "persona-skills"
                / "local"
            )
            marketplace_path = home / ".agents" / "plugins" / "marketplace.json"
            config_path = home / ".codex" / "config.toml"

            install = self.run_cli(
                "install-codex-plugin",
                "--apply",
                "--home",
                str(home),
            )
            reinstall = self.run_cli(
                "install-codex-plugin",
                "--apply",
                "--home",
                str(home),
            )
            status = self.run_cli(
                "codex-plugin-status",
                "--home",
                str(home),
            )
            plugin_link_is_symlink = plugin_link.is_symlink()
            cache_link_is_symlink = cache_link.is_symlink()
            plugin_link_target = plugin_link.resolve(strict=False)
            cache_link_target = cache_link.resolve(strict=False)
            marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
            config = config_path.read_text(encoding="utf-8")

        self.assertEqual(install.returncode, 0, install.stderr)
        self.assertEqual(reinstall.returncode, 0, reinstall.stderr)
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertIn("codex-plugin config: unchanged", reinstall.stdout)
        self.assertTrue(plugin_link_is_symlink)
        self.assertTrue(cache_link_is_symlink)
        self.assertEqual(plugin_link_target, REPO_ROOT)
        self.assertEqual(cache_link_target, REPO_ROOT)
        self.assertEqual(marketplace["name"], "persona-skills-local")
        self.assertEqual(marketplace["plugins"][0]["name"], "persona-skills")
        self.assertEqual(
            marketplace["plugins"][0]["source"]["path"],
            "./.codex/plugins/persona-skills",
        )
        self.assertEqual(
            marketplace["plugins"][0]["policy"]["installation"],
            "INSTALLED_BY_DEFAULT",
        )
        self.assertIn("[marketplaces.persona-skills-local]", config)
        self.assertIn('[plugins."persona-skills@persona-skills-local"]', config)
        self.assertIn("plugin symlink: linked", status.stdout)
        self.assertIn("config plugin: enabled", status.stdout)

    def test_uninstall_codex_plugin_removes_managed_setup(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            home = Path(tmpdir)
            plugin_link = home / ".codex" / "plugins" / "persona-skills"
            marketplace_path = home / ".agents" / "plugins" / "marketplace.json"
            config_path = home / ".codex" / "config.toml"

            install = self.run_cli(
                "install-codex-plugin",
                "--apply",
                "--home",
                str(home),
            )
            uninstall = self.run_cli(
                "uninstall-codex-plugin",
                "--apply",
                "--home",
                str(home),
            )
            status = self.run_cli(
                "codex-plugin-status",
                "--home",
                str(home),
            )
            plugin_link_exists = plugin_link.exists()
            marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
            config = config_path.read_text(encoding="utf-8")

        self.assertEqual(install.returncode, 0, install.stderr)
        self.assertEqual(uninstall.returncode, 0, uninstall.stderr)
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertFalse(plugin_link_exists)
        self.assertEqual(marketplace["plugins"], [])
        self.assertNotIn("persona-skills", config)
        self.assertIn("plugin symlink: absent", status.stdout)


if __name__ == "__main__":
    unittest.main()

# Scripts

Persona Skills の local tooling を置きます。

## `persona-skills.py`

Persona Skills の参照 block、Codex plugin setup、Codex / Claude Code skill directory symlink を管理する bootstrap CLI です。

書き込み操作は default dry-run です。実際に反映するときは `--apply` を明示します。

```bash
python3 scripts/persona-skills.py status
python3 scripts/persona-skills.py install --dry-run
python3 scripts/persona-skills.py install --apply
python3 scripts/persona-skills.py uninstall --dry-run
```

Codex plugin として登録する場合は、repo root を local plugin として symlink し、
personal marketplace と `~/.codex/config.toml` に登録します。

```bash
python3 scripts/persona-skills.py codex-plugin-status
python3 scripts/persona-skills.py install-codex-plugin --dry-run
python3 scripts/persona-skills.py install-codex-plugin --apply
python3 scripts/persona-skills.py uninstall-codex-plugin --dry-run
```

Codex skill directory への symlink 登録は互換確認用です。`/skill-name` の
slash command として表示される前提ではありません。

```bash
python3 scripts/persona-skills.py codex-skills-status
python3 scripts/persona-skills.py install-codex-skills --dry-run
python3 scripts/persona-skills.py install-codex-skills --apply
python3 scripts/persona-skills.py uninstall-codex-skills --dry-run
```

Claude Code の slash skill として登録する場合は、native skill directory へ
symlink します。

```bash
python3 scripts/persona-skills.py claude-skills-status
python3 scripts/persona-skills.py install-claude-skills --dry-run
python3 scripts/persona-skills.py install-claude-skills --apply
python3 scripts/persona-skills.py uninstall-claude-skills --dry-run
```

検証では `--codex-path`、`--claude-path`、`--home`、`--codex-skills-path`、
`--claude-skills-path` を使って、実 home 設定の代わりに一時 file / directory
を指定します。

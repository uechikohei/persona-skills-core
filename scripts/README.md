# Scripts

Persona Skills の local tooling を置きます。

## `persona-skills.py`

Persona Skills の参照 block と Codex native skill symlink を管理する bootstrap CLI です。

書き込み操作は default dry-run です。実際に反映するときは `--apply` を明示します。

```bash
python3 scripts/persona-skills.py status
python3 scripts/persona-skills.py install --dry-run
python3 scripts/persona-skills.py install --apply
python3 scripts/persona-skills.py uninstall --dry-run
```

Codex native skill として登録する場合は、`skills/` 配下の各 skill を
`~/.codex/skills/` へ symlink します。

```bash
python3 scripts/persona-skills.py codex-skills-status
python3 scripts/persona-skills.py install-codex-skills --dry-run
python3 scripts/persona-skills.py install-codex-skills --apply
python3 scripts/persona-skills.py uninstall-codex-skills --dry-run
```

検証では `--codex-path`、`--claude-path`、`--codex-skills-path` を使って、
実 home 設定の代わりに一時 file / directory を指定します。

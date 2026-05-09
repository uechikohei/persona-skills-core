# Scripts

This directory contains local tooling for Persona Skills.

## `persona-skills.py`

Bootstrap CLI for managing Persona Skills reference blocks in agent runtime
Markdown files.

Initial usage keeps writes explicit:

```bash
python3 scripts/persona-skills.py status
python3 scripts/persona-skills.py install --dry-run
python3 scripts/persona-skills.py install --apply
python3 scripts/persona-skills.py uninstall --dry-run
```

Use `--codex-path` and `--claude-path` to test against fixture files instead of
real home configuration.

---
name: public-repo-packaging
description: >-
  Validates staged files before publishing this repository or committing. Use
  before publication, before pushing to GitHub, or when the user asks for a
  safe public snapshot. Runs a checklist against allowlist and denylist.
---

# Public repository packaging

## When to use

- Before publishing the repo or opening a public pull request.
- Before any commit where only notebooks, evaluation scripts, and documentation should appear on the remote.

## Checklist

1. Run `git status` and list staged paths (`git diff --cached --name-only`).
2. Verify **denylist**: no staged path may match data/model/secret patterns (see below).
3. Verify **allowlist**: staged files should be limited to intentional public artifacts.
4. Confirm the final file list with the user or in the PR description when in doubt.

## Allowlist (intended public artifacts)

- `*.ipynb`
- `evaluate_model.py`
- `README.md`
- `*evaluation*.md`, `*vyhodnoceni*.md`
- `.gitignore`
- `.cursor/rules/*`
- `.agent/skills/public-repo-packaging/SKILL.md`

## Denylist (must never be committed)

Same as `.gitignore` and `public-repo-safety` rule:

- `*.csv`, `*.zip`, `*.gz`, `*.7z`, `*.parquet`, `*.feather`, `*.pkl`, `*.joblib`, `*.onnx`, `*.pt`, `*.h5`, `*.db`, `*.sqlite`
- `.env`, `*.key`, `*.pem`, `*.secrets*`
- `data/`, `datasets/`, `raw/`, `exports/`, `venv/`, `.venv/`, `__pycache__/`

## If something forbidden is staged

- Run `git restore --staged -- <path>` for each offending path.
- Do not proceed with `git commit` until `git diff --cached --name-only` is clean against the denylist.

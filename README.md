# Agentic literature research (public artifacts)

This repository publishes **reproducible research surfaces**—Jupyter notebooks, a small evaluation helper, and written evaluation notes—for a literature automation workflow that queries scholarly APIs and optionally synthesizes findings with an LLM.

## What you will find here

| Artifact | Role |
| --- | --- |
| `research_pipeline.ipynb` | End-to-end narrative and code cells for the canonical pipeline layout. |
| `report.ipynb` | Reporting-oriented notebook (figures and tables as produced in your local run). |
| `src/research_lib/notebook/research_pipeline.ipynb` | Library-embedded reference notebook mirroring the same structure. |
| `evaluate_model.py` | CLI helper to **summarize a local `run.json`** (statistics block only). Pass a path to a file you keep outside Git; nothing in this repo reads bundled datasets. |
| `literature_evaluation.md` | Qualitative evaluation of themes, limitations, and reproducibility expectations. |

## What is intentionally excluded

Data exports, downloaded PDF corpora, checkpoints, and secrets belong in **ignored paths** only (see `.gitignore`). This keeps the public tree lightweight and avoids accidental leakage of credentials or participant-level data.

## How to use (high level)

1. Clone the repository and create a virtual environment locally.
2. Install your private fork or companion package that implements `research_lib` if you need the full automation stack; the notebooks document expected stages (search → optional analysis → export).
3. Configure keys in a local `.env` file (never committed).
4. After a local CLI run, point `evaluate_model.py` at the generated `run.json` to inspect aggregate counters without adding that JSON to version control.

## Scientific stance

- Treat LLM-generated synthesis as **hypothesis-generating**, not ground truth.
- Prefer transparent, citation-linked claims; where the notebooks embed statistics, validate them against your rerun.
- When extending to regulated settings, align documentation and validation with your governance process—this repository does not substitute for compliance review.

## Contributing

Keep commits limited to notebooks, evaluation scripts, and documentation. Run through the checklist in `.agent/skills/public-repo-packaging/SKILL.md` before opening a pull request.

## License

Add a `LICENSE` file in your downstream packaging if you redistribute; this public snapshot ships without an embedded license unless one is added in a follow-up commit.

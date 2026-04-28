# Literature evaluation — agentic research pipeline

This document captures a **qualitative evaluation** of outputs from the literature-review workflow (arXiv, Semantic Scholar, optional LLM synthesis). It is meant for readers of the accompanying notebooks, not as clinical or regulatory advice.

## Scope and method

- **Corpus**: abstracts and metadata retrieved programmatically; full-text PDFs may be stored only under a local, gitignored `data/` tree.
- **Synthesis**: Large-language-model steps (when enabled) aggregate themes across papers; outputs should be read as structured summaries with standard limitations (hallucination risk, training cutoffs, citation drift).

## Findings (high level)

1. **Volume and specialization**: Recent years show rapid growth in publications at the intersection of machine learning and clinical decision support, with concentration in imaging and cardiology-related applications.
2. **Regulatory framing**: EU and US frameworks increasingly treat many clinical AI components as high-risk or device-like, emphasizing post-market monitoring and change control.
3. **Evidence quality**: The literature mixes prospective trials with retrospective and observational work; claims about real-world effectiveness require per-study appraisal.
4. **Safety themes**: Dataset bias, automation bias, and opacity of deep models recur as cross-cutting risks in survey and position papers.

## Reproducibility notes

- Re-run the pipeline notebooks after configuring API keys in a **local** `.env` (never committed).
- Use `evaluate_model.py` only on **local** `run.json` artifacts to inspect aggregate statistics without adding data to the repository.

## Limitations

- Abstract-level analysis may miss nuance present only in full text.
- LLM summaries are not peer review; validate critical claims against primary sources.

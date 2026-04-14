# PORTFOLIO_CONTEXT

## Candidate profile
- Final semester MS in AI student
- Target hiring order: MLE first, DE second, DS third
- Applying for full-time roles
- Portfolio goal: appear engineering-first, reproducible, recruiter-friendly, and technically credible
- Main GitHub objective: show end-to-end ownership, architecture clarity, evaluation rigor, and practical relevance

## Portfolio positioning
This GitHub should communicate:
- Applied AI/ML engineer with strong data foundations
- Can build end-to-end ML systems, data pipelines, search/ranking workflows, and modern AI systems
- Stronger portfolio emphasis on MLE and DE than notebook-heavy DS work

## Repo polishing goal
This repository is being polished as a GitHub portfolio artifact, not as an academic submission.
The goal is to:
- remove academic / course-submission feel
- improve engineering clarity
- improve reproducibility
- surface the strongest technical signals quickly
- make the repo understandable to both recruiter skim and technical deep dive

## Repo-specific context
- Repo name: featuremap_pruning
- One-line repo purpose: structured CNN pruning under explicit overall/per-class accuracy guard rails, comparing local hierarchical clustering vs global scoring with deployment-oriented tradeoff analysis
- Why this repo matters for hiring: this is one of the strongest MLE-facing repos in the portfolio because it shows model optimization, PyTorch implementation, latency/MAC analysis, guard-rail-aware evaluation, and deployment tradeoff thinking
- Current state: strong research artifact but weak GitHub artifact; the repo has meaningful experiments, summaries, figures, and report content, but the main execution surface is dominated by monolithic Colab-export-style scripts and lacks recruiter-friendly packaging, README, and reproducible execution
- Target end state: a research-grade MLE showcase repo that preserves the experimentation philosophy while adding a clean README, clearer project structure, one credible supported execution path, visible results, and basic reproducibility/CI signals
- Likely role relevance: strongest for MLE, moderate for DS, weak for DE

## What to preserve
- Preserve the strongest technical substance already present
- Preserve canonical experiment outputs, summary tables, generated figures, and report-quality insights
- Preserve the central research framing: constrained structured pruning under accuracy guard rails
- Preserve the deployment-oriented metrics: parameter reduction, MAC reduction, latency speedup, per-class accuracy drops, and ROI-oriented analysis
- Preserve useful academic artifacts only if they are moved out of the root and archived cleanly

## What to avoid
- Do not optimize for academic grading
- Do not over-reward the project idea if repo execution is weak
- Do not force this repo into a fake product/app framing
- Do not leave Colab-export scripts as the only supported execution path
- Do not keep course clutter in the repo root
- Do not commit secrets, .env files, local paths, or unnecessary large artifacts
- Do not invent fake complexity
- Do not promise full end-to-end retraining reproducibility if that is not realistically supportable yet

## Supported-path philosophy for this repo
This repo is primarily a research / experimentation artifact, not a product system.
Therefore the supported path does NOT need to mean:
- production API
- frontend
- end-user app

Instead, the supported path should mean:
- clear setup instructions
- one credible way to reproduce or inspect the key results
- one clean summary-generation / figure-generation path
- optionally one representative pruning run or smoke path
- clear explanation of what is fully reproducible vs what is partially archival

## Pin-worthiness bar
A repo is pin-worthy only if it has:
- clean root structure
- strong README
- one reproducible or credibly supported execution path
- tests or smoke tests where realistic
- basic CI
- visible results/assets
- a clear project story in under 60 seconds

## Final decision target
At the end of polishing, the repo should be classified as one of:
- Pin now
- Polish more, then pin
- Keep public but not pinned
- Low priority for further portfolio work
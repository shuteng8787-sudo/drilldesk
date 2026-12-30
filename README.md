# DrillDesk

[![Live Portal](https://img.shields.io/badge/Live_Portal-GitHub_Pages-0f766e)](https://shuteng8787-sudo.github.io/drilldesk/)
[![Release](https://img.shields.io/github/v/release/shuteng8787-sudo/drilldesk)](https://github.com/shuteng8787-sudo/drilldesk/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Interactive, zero-video, zero-hype **AI workplace skill drills, living role playbooks, fluency scorecard, and anti-hype weekly filter** — EN-first with built-in 1-click **EN / 中文** bilingual switching.

**Live Portal**: <https://shuteng8787-sudo.github.io/drilldesk/>

> **Sandbox Notice**: DrillDesk is an independent experimental project in the Layer-1 sandbox. All interactive drills, templates, and assessments run 100% client-side in your browser with zero backend LLM calls and zero personal data collection.

## What It Answers

- **Can non-engineering staff spot AI hallucinations, redact PII before pasting, and fix broken prompts in 3 minutes?** → Browser-local bilingual drills with instant deterministic grading (`/gym/`).
- **Which daily workflows for HR, Finance, Ops, Marketing, and PM actually save time without leaking sensitive data?** → Role-specific playbooks with explicit never-paste redlines (`/playbooks/`).
- **Which paid AI wrapper subscriptions can be replaced cleanly with free native workflows?** → Calm weekly anti-hype filter and savings matrix (`/digest/`).

## 30-Second Local Build (Zero LLM Tokens)

```bash
git clone --depth 1 https://github.com/shuteng8787-sudo/drilldesk.git
cd drilldesk
python f1-hallucination-gym/collector.py && python ops/build_site.py
```

## Four Tracks

- **#18 · Hallucination & Privacy Gym** (`/gym/`): 3-minute deterministic workplace drills across three failure modes — *Spot the Hallucination*, *Redact PII Before Pasting*, and *Fix the Broken Prompt* — with instant grading, explanations, and UTC-seeded daily featured rotation.
- **#19 · Living Role Playbooks** (`/playbooks/`): Copy-paste AI SOPs for six non-technical roles (*HR & Recruiting*, *Finance & Ops*, *Marketing & E-Commerce*, *Admin & PM*, *Solo Freelancer*, *Research & Education*) featuring explicit *never-paste redlines*, 3-step verification checklists, time-saved estimates, and live verification changelogs.
- **#20 · 3-Minute AI Fluency Scorecard** (`/scorecard/`): 12 scenario-based questions across five dimensions (*Prompt Precision*, *Hallucination Defense*, *Privacy Hygiene*, *Workflow Design*, *Hype Immunity*) generating an instant SVG radar/bar profile, tier badge, shareable summary card, and 7-day remediation links back to F1/F2.
- **#21 · No-Hype Weekly Filter** (`/digest/`): Calm weekly reality check — *3 Things Worth 5 Minutes*, *10 Viral Hype Claims to Ignore*, and a *Wrapper-Savings Matrix* comparing overpriced AI wrappers against free native workflows.

## Local Verification

```bash
python f1-hallucination-gym/collector.py
python f2-role-playbooks/collector.py
python f3-fluency-scorecard/collector.py
python f4-nohype-digest/collector.py
python ops/build_site.py
python ops/run_nightly.py
```

## License

MIT License. Educational content only — not legal, compliance, or HR policy advice.

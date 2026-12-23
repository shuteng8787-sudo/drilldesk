# DrillDesk (06 · #18–#21 · Layer-1 Sandbox)

Interactive, zero-video, zero-hype **AI workplace skill drills, living role playbooks, fluency scorecard, and anti-hype weekly filter** — EN-first with built-in 1-click **EN / 中文** bilingual switching.

> **Sandbox Notice**: DrillDesk is an independent experimental project in the Layer-1 sandbox. All interactive drills, templates, and assessments run 100% client-side in your browser with zero backend LLM calls and zero personal data collection.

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

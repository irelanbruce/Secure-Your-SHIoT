# Phase 4 | Scenario-to-Runbook Routing Prototype

This is an **offline, deterministic Python rules engine**, not a generative AI integration or live threat detector. Microsoft Copilot assisted with code and test creation.

## Demonstrated
- Scenario keyword classification and routing to existing runbooks.
- Explicit `unclassified` outcome when evidence is insufficient.
- JSON report generation with mandatory human review and no authorized device actions.
- Reproducible unit tests and fictional scenario fixtures.

## Quick start (Python 3.9+, no dependencies)
```bash
python -m unittest discover -s tests -v
python src/scenario_router.py --scenario "Unknown device appeared on my network" --output demo_report.json
```

## Human oversight gate
Every output includes `human_review_required: true`, `approval_status: pending_human_review`, and `consequential_actions_permitted: false`. A human must validate evidence and explicitly approve any real-world action outside this prototype. **The tool never changes device configurations.**

## Known limitations
Keyword rules can miss synonyms or produce false positives. No calibrated risk scoring, model inference, device access, or automated remediation. Reports are based on unverified descriptions, not observed incidents. Never enter actual passwords, private logs, or identifying home-network data into public demonstrations.

## Next milestone
Test an optional generative AI explanation layer with sanitized inputs, provenance, and human review. Do not call this prototype an AI classifier until a real model is integrated and evaluated.

## Publishing
Upload `src/scenario_router.py`, `tests/test_scenario_router.py`, `examples/scenarios.json`, and adapt README text to the existing GitHub repository. No retired website references.

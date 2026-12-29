# Secure Your SHIoT | IoT Security Operations Toolkit

**AI-assisted cybersecurity portfolio project by Bruce Irelan**  
**Release:** RB-001 prototype v0.1 | **Status:** Offline validation demo, not a production security tool

Convert smart-home cybersecurity guidance into operational playbooks, runbooks, and testable Python automation.

## What works today
- PB-001: Asset Discovery and Risk Assessment design.
- RB-001: Authorized IoT device discovery and inventory reconciliation procedure.
- Offline Python validator checks the 20-column inventory schema, missing fields, duplicate IDs, and fields requiring review.
- Synthetic evidence demonstrates three records processed, two flagged for review, zero validation errors.

## Repository map
- `docs/playbooks/PB-001.md`: assessment policy and illustrative risk rubric.
- `docs/runbooks/RB-001.md`: step-by-step authorized workflow.
- `src/rb001_inventory_validator.py`: offline CSV validator.
- `templates/device_inventory.csv`: blank 20-column CSV.
- `examples/synthetic_inventory.csv`: fictional sample only.
- `tests/test_validator.py`: automated regression tests.
- `evidence/`: reproducible synthetic test outputs.

## Quick start (Python 3.9+, standard library only)
```bash
python src/rb001_inventory_validator.py examples/synthetic_inventory.csv --output demo_report.json
python -m unittest discover -s tests -v
```
Expected sample: `status: needs_review`, `records: 3`, two review entries, zero errors. `demo_report.json` is generated locally and ignored by Git.

## Security and privacy
This tool **does not** scan networks, detect intrusions, assign risk scores, or change devices. Run it only on authorized inventory data. Never commit actual device identifiers, home-network exports, credentials, tokens, personal data, or private assessment reports to public GitHub. `.gitignore` excludes common private filenames but is not a substitute for manual review.

## AI transparency
Microsoft Copilot assisted with documentation, code, and test design. Python validation is deterministic, not AI-based. Human review is required for security conclusions and remediation. No live-device integration has been demonstrated.

## Roadmap
1. Extend PB-001 with evidence-backed risk triage and private remediation tracking.
2. Expand remaining runbooks and validate manufacturer-specific guidance.
3. Build an interactive GitHub Pages demo using synthetic scenarios.
4. Evaluate an AI assistant against controlled examples and disclose limitations.

## Attribution
Derived from Bruce Irelan's *Secure Your SHIoT* manuscript. Project resources are intended to be hosted exclusively on GitHub/GitHub Pages. No inactive domains or retired service links are included.

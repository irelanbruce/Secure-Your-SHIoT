# Secure Your SHIoT | AI-Assisted Cybersecurity Operations Toolkit

**Secure Your SHIoT** is an educational cybersecurity operations toolkit for authorized home and small-business Internet of Things (IoT) environments. It combines deterministic scenario routing, inventory-quality validation, structured cybersecurity documentation, and an optional AI-assisted explanation layer with explicit human-review safeguards.

The project demonstrates how cybersecurity procedures, operational tooling, and AI-assisted development can be organized into a transparent, reproducible portfolio project. It is designed for learning, evaluation, and controlled demonstrations—not production deployment or autonomous security operations.

## Live Demonstration

Explore the interactive [GitHub Pages demonstration](https://irelanbruce.github.io/Secure-Your-SHIoT/).

The public demonstration is a **static, browser-based portfolio interface**. It presents synthetic scenarios and project workflows without accessing live devices, networks, credentials, or external AI services. It does not provide live threat monitoring or perform remediation.

## Repository

- [Secure-Your-SHIoT on GitHub](https://github.com/irelanbruce/Secure-Your-SHIoT)
- [License](./LICENSE)

## Project Purpose

The toolkit organizes defensive IoT cybersecurity work around:

- Repeatable assessment and response procedures
- Deterministic scenario-to-runbook routing
- Structured inventory validation
- Human-reviewed decision points
- AI-assisted explanation and development workflows
- Synthetic evidence suitable for public demonstration

The project emphasizes authorization, evidence quality, uncertainty, safety, privacy, and accountability.

## Cybersecurity Playbooks and Runbooks

The project is organized around **five cybersecurity playbooks**:

1. **PB-001 — Asset Discovery and Risk Assessment**
2. **PB-002 — Network and Device Hardening**
3. **PB-003 — Identity, Access, and Privacy Protection**
4. **PB-004 — Incident Response**
5. **PB-005 — Continuous Security Improvement**

The documentation includes **18 operational runbooks** (`RB-001` through `RB-018`) covering discovery, inventory reconciliation, network hardening, segmentation, device security, identity and access, privacy, incident-oriented procedures, and ongoing improvement.

These documents are educational drafts and operational frameworks. They require adaptation, authorization, manufacturer verification, and human approval before use in a real environment.

## Core Technical Capabilities

### Python Inventory Validation

`src/rb001_inventory_validator.py` performs offline validation of the 20-column inventory template. It checks:

- Exact CSV header/schema compatibility
- Required fields
- Duplicate asset IDs
- Malformed rows
- Missing or unverified review fields
- Empty inventories

The validator produces a local JSON report and does not scan networks or modify devices.

### Deterministic Scenario Routing

`src/scenario_router.py` routes synthetic scenario descriptions to relevant runbooks using deterministic keyword rules. It explicitly reports:

- Classified or `unclassified` outcomes
- Recommended runbooks
- Review questions
- Evidence status and uncertainty
- Required human review
- Pending approval status
- Disabled consequential-action authorization

No rule match is treated as proof of a threat.

### Optional AI-Assisted Explanation

`src/ai_assessment.py` provides an optional OpenAI-compatible explanation layer. It:

- Preserves deterministic routing as the authoritative assessment
- Uses sanitized text and structured rule results
- Requests constrained JSON output
- Reports model failures and unverified explanations
- Never overrides human approval gates
- Never authorizes device changes

The optional integration was successfully tested locally using fictional, sanitized data. **This local integration test is distinct from the static public GitHub Pages demonstration**, which does not call an API or require credentials.

## Human Oversight and Approval Safeguards

Human oversight is mandatory. Generated reports include:

- `human_review_required: true`
- `approval_status: pending_human_review`
- `consequential_actions_permitted: false`

AI explanations and automated classifications are advisory only. A human reviewer must validate evidence, confirm scope and authorization, assess uncertainty, and explicitly approve any real-world action outside the prototype.

The toolkit never:

- Changes device configurations
- Performs live network monitoring
- Executes device commands
- Authorizes or performs autonomous remediation
- Treats an unverified description as a confirmed incident

## Automated Testing

The repository contains **18 passing automated tests** covering scenario routing, human approval gates, inventory validation, malformed input, synthetic evidence, and optional AI behavior.

Run all tests with Python 3.9+:

```bash
python -m unittest discover -s tests -v
```

## Quick Start

No third-party Python dependencies are required for the core toolkit.

### Run Scenario Routing

Use only fictional or sanitized scenarios:

```bash
python src/scenario_router.py --scenario "Unknown device appeared on my network" --output demo_report.json
```

### Validate a Synthetic Inventory

```bash
python src/rb001_inventory_validator.py examples/synthetic_inventory.csv --output demo_inventory_report.json
```

The sample inventory is synthetic and should not be replaced with private, identifying, or credential-bearing data in a public repository.

### Run the Existing Test Suite

```bash
python -m unittest discover -s tests -v
```

## Technology Stack

- **Python 3.9+** for scenario routing, inventory validation, and optional AI integration
- **Python standard library** for CSV processing, JSON reporting, argument parsing, and unit testing
- **OpenAI-compatible HTTPS API support** for optional, locally configured explanation generation
- **GitHub Actions** for Python test and simulated inventory validation workflows
- **GitHub Pages** for the static interactive portfolio demonstration
- **Markdown** for cybersecurity playbooks and operational runbooks

## AI-Assisted Development Approach

Microsoft Copilot assisted with code, test, and documentation creation. AI assistance was used as a development aid rather than as an authority: deterministic behavior and human safeguards were implemented explicitly, outputs were reviewed, and the repository includes reproducible tests and synthetic fixtures.

The optional AI explanation layer is advisory and unverified. Model-generated text must be checked against evidence and reviewed by a human before any operational decision.

## Project Limitations

- Keyword routing can miss synonyms or produce false positives.
- No calibrated risk model, live telemetry, or device/network access is provided.
- Reports are based on user descriptions or synthetic data, not verified incidents.
- The 18 runbooks and five-playbook structure are educational documentation, not proof of an operationally deployed security program.
- Manufacturer-specific instructions and security claims require independent verification.
- The local AI integration test demonstrates only a controlled, fictional-data workflow; it does not imply live monitoring or autonomous operation.
- The static public demonstration does not make API calls or access private systems.

## Educational-Use Disclaimer

This repository is provided for educational and portfolio purposes. It does not constitute operational cybersecurity advice, incident-response authorization, or proof of compliance. Use of real systems requires authorization, qualified review, current manufacturer guidance, evidence-preserving procedures, and applicable organizational approvals.

Never enter passwords, API keys, access tokens, private logs, identifying home-network data, or real device inventories into public demonstrations or repository examples.

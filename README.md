<!-- Language Switcher -->
<p align="right">
  🇬🇷 <a href="README.el.md">Ελληνικά</a> |
  🇬🇧 <strong>English</strong>
</p>

# Cybersecurity Regulatory Applicability Decision-Support System (CRADSS) in Greek Language

**Deterministic Decision-Support Tool (Non-AI, Non-Legal)**

## Purpose

This application serves as a preliminary applicability assessment tool for cybersecurity regulations (EU/US), designed to help organizations:
*   Identify which regulations (e.g., **GDPR, NIS2, DORA, CRA, AI Act**) may require legal review.
*   Understand *why* a regulation appears relevant.
*   Explicitly recognize uncertainty factors before taking compliance actions.
*   Avoid false certainty and automated legal conclusions.

The system is rule-based, auditable, and fully reproducible.

## What This Tool Does NOT Do

*   ❌ Provide legal advice
*   ❌ Determine compliance
*   ❌ Replace legal or regulatory counsel
*   ❌ Declare binding applicability
*   ❌ Infer obligations from news or articles

## Architecture & Principles

The system is strictly separated into three independent layers:

### 1️⃣ Applicability Engine (Deterministic)
Based on explicit rules and user selections (Location, Sector, Activities, Size).
It produces:
*   Potential regulations.
*   Confidence levels (**DEFINITELY**, **LIKELY**, **POSSIBLY**, **UNKNOWN**).
*   Uncertainty factors.

### 2️⃣ Uncertainty & Confidence Model
Every regulation comes with explicit uncertainty flags (e.g., "National transposition required", "Role unclear"). This prevents over-reliance on the tool.

### 3️⃣ Regulatory Updates (Informational)
Updates on regulatory developments are kept separate from the logic engine. They do not influence the deterministic results.

## Covered Regulations (Examples)

*   **GDPR**: General Data Protection Regulation
*   **NIS2**: Network and Information Security Directive
*   **DORA**: Digital Operational Resilience Act (Financial Sector)
*   **CRA**: Cyber Resilience Act (Products with Digital Elements)
*   **AI Act**: Artificial Intelligence Act

## Intended Users

*   Compliance Officers
*   Legal Counsel
*   Risk Managers
*   Regulators

## Legal Disclaimer

⚠️ **This tool provides informational decision support only.**
It does not constitute legal advice. Users must consult with qualified legal and regulatory professionals.

## License

MIT License — see LICENSE file.

# Project Governance

This document defines how the Cybersecurity Regulatory Applicability Decision-Support System (CRADSS) is governed.

Because this project operates at the intersection of **technology, law, and regulation**, governance prioritizes **epistemic responsibility over velocity**.

---

## 🏛️ Governance Model

CRADSS follows a **Benevolent Maintainer Model** with strict domain constraints.

### Maintainer Responsibilities
The maintainer is responsible for:
- Preserving the system’s epistemic integrity
- Approving or rejecting contributions
- Ensuring legal and regulatory humility
- Maintaining decision boundaries
- Managing releases and versioning

There is no voting committee. Final decisions rest with the maintainer.

---

## 🧭 Guiding Principles

All governance decisions follow these principles:

### 1. Epistemic Humility
The system must never imply certainty where uncertainty exists.

### 2. Professional Defensibility
Outputs must be explainable to:
- Lawyers
- Regulators
- Auditors
- Risk committees

### 3. Safety Over Convenience
If a feature increases usability but risks misinterpretation, it will be rejected.

### 4. Stability Over Growth
Adoption is secondary to correctness and defensibility.

---

## 🔄 Decision-Making Process

### Changes to Core Logic
- Require explicit rationale
- Must document how uncertainty is handled
- Must include tests
- May require external expert consultation

### Changes to UI/UX
- Must reinforce decision boundaries
- Must not visually imply compliance
- Must preserve disclaimers and warnings

### New Regulations
- Must include:
  - Scope ambiguity analysis
  - Known gray areas
  - Explicit uncertainty factors
- Cannot be added as binary logic

---

## 🛑 Governance Red Lines

The following are **absolute red lines**:

- Removing or weakening disclaimers
- Presenting results as compliance determinations
- Automating legal interpretation
- Introducing AI-generated legal conclusions
- Optimizing for sales, marketing, or “conversion”

Crossing these will result in rejection or rollback.

---

## 📦 Versioning Policy

CRADSS follows **semantic versioning with epistemic meaning**:

- **Major version**: Changes to confidence model or decision boundaries
- **Minor version**: New regulations or factors
- **Patch version**: Bug fixes, documentation, UI improvements

Every release is dated and documented.

---

## ⚠️ Legal & Regulatory Position

CRADSS:
- Is not certified
- Is not endorsed by regulators
- Makes no compliance claims
- Does not guarantee completeness or correctness

Governance decisions always err on the side of **over-disclosure of limitations**.

---

## 🔍 Conflict Resolution

If disagreements arise:
- Technical disputes → maintainer decision
- Legal interpretation disputes → deference to uncertainty
- Scope disputes → default to UNKNOWN

There is no escalation beyond the maintainer.

---

## 🔐 Stewardship Commitment

The maintainer commits to:
- Acting in good faith
- Preserving professional integrity
- Avoiding misleading representations
- Prioritizing user safety over reputation or growth

---

## 📌 Final Statement

CRADSS is governed as a **professional decision-support instrument**, not a product.

Its credibility depends not on how often it is right, but on **how clearly it admits when it might be wrong**.

---

**License:** MIT  
**Governance Model:** Benevolent Maintainer  
**Last Updated:** January 2026

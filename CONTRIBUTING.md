# Contributing Guidelines

Thank you for your interest in contributing to the Cybersecurity Regulatory Applicability Decision-Support System (CRADSS).

This project operates in a **legally sensitive domain**. As such, contributions are welcome, but **must adhere to strict epistemic and professional standards**.

---

## 🎯 Project Philosophy

CRADSS is **not** a compliance engine.

It is a **decision-support system** designed to:
- Identify *potential* regulatory applicability
- Explicitly model uncertainty
- Prevent false certainty
- Support (not replace) legal judgment

Any contribution that undermines these principles will be rejected.

---

## ✅ What We Accept

We welcome contributions that:

### 🛠️ Technical Improvements
- Code quality, refactoring, and performance improvements
- Test coverage (unit / integration)
- Security hardening
- Accessibility improvements
- Documentation clarity

### 📚 Regulatory Logic (With Constraints)
- Improvements to **confidence factor modeling**
- Clearer articulation of uncertainty
- Additional machine-readable reasoning
- New regulations **only if uncertainty is explicitly modeled**

### 📄 Documentation
- Clarifications that improve professional understanding
- Legal-technical boundary explanations
- Usage guidance for compliance professionals

---

## ❌ What We Do NOT Accept

The following will be rejected **without discussion**:

❌ Any code that:
- Claims legal certainty
- Uses deterministic language like *“applies”, “is required”, “must comply”*
- Collapses uncertainty into boolean outcomes
- Presents results as legal conclusions

❌ Any AI-driven feature that:
- Generates legal advice
- Recommends compliance actions
- Suggests “what to do” beyond escalation to professionals

❌ Any attempt to:
- Market the tool as a compliance solution
- Rebrand it as “automated compliance”
- Reduce disclaimers or decision boundaries

---

## 🧠 Design Rules (Non-Negotiable)

All contributions must respect these rules:

1. **Uncertainty-first design**
   - Default confidence is `UNKNOWN`
   - Confidence must be *earned*, not assumed

2. **Explainability**
   - Every confidence level must be explainable
   - Machine-readable factors are mandatory

3. **Auditability**
   - Outputs must be defensible in regulatory or legal review
   - “Why” matters more than “what”

4. **No Legal Advice**
   - The system must always defer to qualified professionals

---

## 🧪 Testing Requirements

Any contribution that modifies logic **must include tests**.

Minimum expectations:
- Unit tests for confidence scoring
- Regression tests for default `UNKNOWN`
- Tests that demonstrate uncertainty preservation

Pull requests without tests may be closed.

---

## 🔐 Security & Responsible Disclosure

If you discover:
- Security vulnerabilities
- Injection risks
- Logic flaws that could mislead users

**Do not open a public issue.**

Instead, contact the maintainer privately.

---

## 📜 Licensing

By contributing, you agree that:
- Your contributions are licensed under the **MIT License**
- You have the right to submit the contribution
- You are not submitting proprietary or confidential material

---

## 🧑⚖️ Final Note

This project exists to **raise the bar** for how compliance tooling is built.

If your contribution:
- Improves clarity
- Preserves humility
- Respects legal reality

It will be welcomed.

If it adds certainty where none exists, it will not.

Thank you for contributing responsibly.

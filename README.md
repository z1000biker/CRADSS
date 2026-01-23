# Cybersecurity Regulatory Applicability Decision-Support System (CRADSS)

## What This Is
A deterministic tool that identifies **which cybersecurity regulations require legal review** based on organizational characteristics.

## What This Is NOT
- Not legal advice
- Not compliance certification
- Not AI-driven
- Not automated decision-making

## Design Principles
- Default to uncertainty
- Confidence must be earned
- Every conclusion must be explainable
- No probabilistic reasoning
- No hallucinations

## Output
Each regulation includes:
- Confidence level
- Explicit uncertainty factors
- Human-readable reasoning
- Required next verification steps

## Intended Users
- Compliance officers
- Legal counsel
- Risk managers
- Regulators (assessment review)

## Legal Position
This system supports **due diligence**, not legal determination.

## Frontend
The frontend (`index.html`) is designed with:
- No conversational UI (NO CHAT)
- Structured explanations only
- Confidence factors always visible
- Decision boundary first

### UI Principles
- “Why this appears” (deterministic text)
- “What you must verify”
- “What we did NOT ask you”

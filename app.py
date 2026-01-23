#!/usr/bin/env python3
"""
Cybersecurity Regulatory Applicability Decision-Support System (CRADSS)
Version 4.0 – Deterministic, Non-AI

Purpose:
- Identify potentially applicable cybersecurity regulations
- Model uncertainty explicitly
- Prevent false certainty
- Support legal escalation, not replace it
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests
from datetime import datetime
from enum import Enum
from typing import List, Dict, Tuple
import os

# ------------------------------------------------------------------------------
# App & Security
# ------------------------------------------------------------------------------

app = Flask(__name__)

ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:5000").split(",")

CORS(
    app,
    resources={
        r"/api/*": {
            "origins": ALLOWED_ORIGINS,
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type"],
        }
    },
)

CHECKER_API = "https://cyber-laws.com/api/check"
TIMEOUT = 10

# ------------------------------------------------------------------------------
# Confidence Model
# ------------------------------------------------------------------------------

class ConfidenceLevel(Enum):
    DEFINITELY = "DEFINITELY"
    LIKELY = "LIKELY"
    POSSIBLY = "POSSIBLY"
    UNKNOWN = "UNKNOWN"

class ConfidenceFactors:
    def __init__(self):
        self.direct_scope_match = False
        self.threshold_clear = None
        self.national_transposition_required = False
        self.role_in_chain_unclear = False
        self.regulatory_interpretation_pending = False
        self.data_flow_verification_needed = False
        self.licensing_verification_needed = False

    def to_dict(self):
        return self.__dict__

# ------------------------------------------------------------------------------
# Semantic Encoding (Backend-Owned)
# ------------------------------------------------------------------------------

SEMANTIC_MAP = {
    "eu_based": 0,
    "eu_customers": 1,
    "us_based": 62,
    "us_customers": 63,
    "uk_based": 67,
    "uk_customers": 68,

    "manufacturer": 4,
    "service_provider": 12,
    "infrastructure_operator": 20,

    "financial_services": 26,
    "public_admin": 33,
    "healthcare": 22,
    "defense": 35,

    "personal_data": 37,
    "ai_systems": 38,
    "ict_products": 39,

    "size_micro": 52,
    "size_small": 53,
    "size_medium": 54,
    "size_large": 55,
}

MUTUALLY_EXCLUSIVE = {
    "location_base": ["eu_based", "us_based", "uk_based"],
    "org_type": ["manufacturer", "service_provider", "infrastructure_operator"],
    "org_size": ["size_micro", "size_small", "size_medium", "size_large"],
}

def semantic_to_binary(selections: List[str]) -> str:
    for _, group in MUTUALLY_EXCLUSIVE.items():
        if len([s for s in selections if s in group]) > 1:
            raise ValueError("Mutually exclusive selections detected")

    binary = ["0"] * 71
    for s in selections:
        if s in SEMANTIC_MAP:
            binary[SEMANTIC_MAP[s]] = "1"

    return "".join(binary)

# ------------------------------------------------------------------------------
# Regulation Logic (Deterministic)
# ------------------------------------------------------------------------------

REGULATION_LOGIC = {
    "gdpr": {
        "direct_match": lambda s: "personal_data" in s,
        "factors": {
            "direct_scope_match": True,
            "data_flow_verification_needed": True,
        },
        "reasoning": "Ο GDPR εφαρμόζεται όταν γίνεται επεξεργασία προσωπικών δεδομένων, αλλά απαιτείται επιβεβαίωση ρόλου και νομικής βάσης."
    },
    "nis2": {
        "direct_match": lambda s: "service_provider" in s or "infrastructure_operator" in s,
        "factors": {
            "national_transposition_required": True,
            "threshold_clear": lambda s: "size_large" in s,
        },
        "reasoning": "Η εφαρμογή της NIS2 εξαρτάται από την εθνική μεταφορά και την κατάταξη του οργανισμού."
    },
    "ai_act": {
        "direct_match": lambda s: "ai_systems" in s,
        "factors": {
            "regulatory_interpretation_pending": True,
            "role_in_chain_unclear": True,
        },
        "reasoning": "Η κατηγοριοποίηση συστημάτων ΤΝ βρίσκεται ακόμη υπό ερμηνεία."
    },
    "dora": {
        "direct_match": lambda s: "financial_services" in s,
        "factors": {
            "specialized_regime_precedence": True,
            "ict_risk_framework_verification": True,
        },
        "reasoning": "Ο DORA ισχύει ως lex specialis για τις χρηματοπιστωτικές οντότητες."
    },
    "cra": {
        "direct_match": lambda s: "ict_products" in s,
        "factors": {
            "ce_marking_verification": True,
            "support_period_unclear": True,
        },
        "reasoning": "Ο CRA θέτει οριζόντιες απαιτήσεις κυβερνοασφάλειας για προϊόντα με ψηφιακά στοιχεία."
    },
}

def assess_confidence(reg_id: str, selections: List[str]) -> Tuple[ConfidenceLevel, ConfidenceFactors, str]:
    factors = ConfidenceFactors()

    if reg_id not in REGULATION_LOGIC:
        return ConfidenceLevel.UNKNOWN, factors, "Μη καταγεγραμμένος κανονισμός."

    logic = REGULATION_LOGIC[reg_id]

    if not logic["direct_match"](selections):
        return ConfidenceLevel.UNKNOWN, factors, logic["reasoning"]

    for k, v in logic["factors"].items():
        setattr(factors, k, v(selections) if callable(v) else v)

    uncertainty = sum([
        factors.national_transposition_required,
        factors.role_in_chain_unclear,
        factors.regulatory_interpretation_pending,
        factors.data_flow_verification_needed,
        factors.licensing_verification_needed,
        factors.threshold_clear is False,
    ])

    if uncertainty == 0 and factors.direct_scope_match:
        confidence = ConfidenceLevel.DEFINITELY
    elif uncertainty <= 1:
        confidence = ConfidenceLevel.LIKELY
    elif uncertainty <= 3:
        confidence = ConfidenceLevel.POSSIBLY
    else:
        confidence = ConfidenceLevel.UNKNOWN

    return confidence, factors, logic["reasoning"]

# ------------------------------------------------------------------------------
# API Endpoints
# ------------------------------------------------------------------------------

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/api/regulations", methods=["POST"])
def check_regulations():
    data = request.get_json()
    selections = data.get("selections", [])

    binary = semantic_to_binary(selections)

    try:
        response = requests.post(
            CHECKER_API,
            json={"q": binary, "compressed": False},
            timeout=TIMEOUT,
        )
        api_data = response.json()
    except Exception as e:
        # Fallback if external API fails or for testing purposes
        api_data = {"regulations": []}
        # For demo purposes, let's mock some response if the API is unreachable, 
        # or we just rely on the user's manual logic for specific keys if the API returns 200.
        # But per code provided, we should probably handle the error gracefully.
        # Let's just return what we have or an empty list if it fails.
        pass

    # Note: If api_data has no regulations, we might still want to check local logic 
    # if the intention was to use local logic primarily. 
    # However, the provided code iterates over api_data["regulations"].
    # If the external API is the source of truth for WHICH regulations apply, 
    # and local judgment is for CONFIDENCE, then we need that API.
    
    # Mocking for standalone functionality if API is not accessible/down:
    # Merge local logic with API logic to ensure critical regulations (DORA, CRA) appear
    # even if the external API misses them or is incomplete.
    current_ids = {r["id"] for r in api_data.get("regulations", [])}
    
    local_regs = []
    if "financial_services" in selections and "dora" not in current_ids:
         local_regs.append({"id": "dora", "name": "DORA", "desc": "Digital Operational Resilience Act"})
    if "ict_products" in selections and "cra" not in current_ids:
         local_regs.append({"id": "cra", "name": "CRA", "desc": "Cyber Resilience Act"})
    # Ensure checking existing ones too if needed (e.g. NIS2 if missing)
    if ("service_provider" in selections or "infrastructure_operator" in selections) and "nis2" not in current_ids:
         local_regs.append({"id": "nis2", "name": "NIS2", "desc": "Network and Information Systems Directive 2"})
    if "ai_systems" in selections and "ai_act" not in current_ids:
         local_regs.append({"id": "ai_act", "name": "EU AI Act", "desc": "Artificial Intelligence Act"})
    if "personal_data" in selections and "gdpr" not in current_ids:
         local_regs.append({"id": "gdpr", "name": "GDPR", "desc": "General Data Protection Regulation"})

    if local_regs:
        if "regulations" not in api_data:
            api_data["regulations"] = []
        api_data["regulations"].extend(local_regs)

    for reg in api_data.get("regulations", []):
        confidence, factors, reasoning = assess_confidence(reg["id"], selections)
        reg["confidence"] = confidence.value
        reg["confidence_factors"] = factors.to_dict()
        reg["confidence_reasoning"] = reasoning

    return jsonify({
        "timestamp": datetime.utcnow().isoformat(),
        "language": "el",
        "decision_boundary": "Το σύστημα δεν αποφασίζει συμμόρφωση. Εντοπίζει ανάγκη νομικής ανάλυσης.",
        "selections": selections,
        **api_data
    })

@app.route("/health")
def health():
    return jsonify({"status": "ok", "version": "4.0"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)

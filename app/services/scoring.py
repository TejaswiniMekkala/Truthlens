from app.services.evidence_checker import check_evidence
from app.services.language_detector import detect_language_pattern
from app.services.source_checker import check_source_trust


def calculate_truth_score(claim: str):
    # Individual signals
    evidence_score = check_evidence(claim)
    source_trust = check_source_trust(claim)
    language_score, language_pattern = detect_language_pattern(claim)

    # Weighted scoring
    truth_score = (
        0.4 * evidence_score +
        0.3 * source_trust +
        0.3 * language_score
    )

    # Risk classification
    if truth_score <= 0.2:
        risk = "fake"
    elif truth_score <= 0.5:
        risk = "misleading"
    elif truth_score <= 0.75:
        risk = "partially_true"
    else:
        risk = "verified"

    # Confidence
    if truth_score > 0.75 or truth_score < 0.25:
        confidence = "high"
    elif 0.4 <= truth_score <= 0.6:
        confidence = "low"
    else:
        confidence = "medium"

    # Explanation generation
    explanation_parts = []

    if evidence_score < 0.4:
        explanation_parts.append("No strong scientific evidence found")

    if source_trust < 0.5:
        explanation_parts.append("No credible sources referenced")

    if language_pattern != "neutral":
        explanation_parts.append(f"Language appears {language_pattern}")

    if not explanation_parts:
        explanation_parts.append("Claim appears supported by evidence and neutral language")

    explanation = ". ".join(explanation_parts)

    return {
        "truth_score": round(truth_score, 2),
        "confidence": confidence,
        "risk_level": risk,
        "signals": {
            "evidence_score": round(evidence_score, 2),
            "source_trust": round(source_trust, 2),
            "language_pattern": language_pattern
        },
        "explanation": explanation
    }
def detect_language_pattern(claim: str):
    claim_lower = claim.lower()

    sensational_keywords = ["miracle", "100% cure", "shocking", "guaranteed"]
    emotional_keywords = ["fear", "danger", "panic", "urgent", "act now"]

    score = 1.0
    pattern = "neutral"

    if any(word in claim_lower for word in sensational_keywords):
        score -= 0.4
        pattern = "sensational"

    if any(word in claim_lower for word in emotional_keywords):
        score -= 0.3
        pattern = "emotional"

    score = max(0, score)

    return score, pattern
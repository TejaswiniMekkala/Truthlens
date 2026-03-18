def check_evidence(claim: str):
    claim_lower = claim.lower()

    scientific_keywords = ["study", "research", "data", "journal", "evidence"]
    conspiracy_keywords = ["hoax", "fake", "secret", "hidden truth"]

    score = 0.5

    if any(word in claim_lower for word in scientific_keywords):
        score += 0.3

    if any(word in claim_lower for word in conspiracy_keywords):
        score -= 0.3

    score = min(max(score, 0), 1)

    return score
def check_source_trust(claim: str):
    claim_lower = claim.lower()

    trusted_sources = ["who", "cdc", "nasa", "harvard", "mit"]
    
    score = 0.3  # default low trust

    if any(source in claim_lower for source in trusted_sources):
        score = 0.9

    return score
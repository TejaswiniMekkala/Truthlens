from pydantic import BaseModel
from typing import Dict

class ClaimRequest(BaseModel):
    claim: str


class SignalOutput(BaseModel):
    evidence_score: float
    source_trust: float
    language_pattern: str


class ClaimResponse(BaseModel):
    truth_score: float
    confidence: str
    risk_level: str
    signals: SignalOutput
    explanation: str
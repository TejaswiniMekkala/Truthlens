from fastapi import APIRouter
from app.models.schema import ClaimRequest
from app.services.scoring import calculate_truth_score

router = APIRouter()

@router.post("/verify_claim")
def verify_claim(data: ClaimRequest):
    result = calculate_truth_score(data.claim)
    return result

from fastapi import APIRouter, HTTPException

from schemas.quiz import AnswerSubmission
from data.quiz_data import QUESTION_WEIGHTS
from services.scoring import calculate_scores

from database import save_result, get_result


router = APIRouter(
    prefix="/results",
    tags=["Results"]
)


# Calculate and save personality
@router.post("/")
def submit_answers(submission: AnswerSubmission):

    result = calculate_scores(
        submission.answers,
        QUESTION_WEIGHTS
    )

    result_id = save_result(
        submission.answers,
        result["scores"],
        result["dominant_character"]
    )

    return {
        "message": "Personality calculated and saved!",
        "result_id": result_id,
        "scores": result["scores"],
        "dominant_character": result["dominant_character"]
    }


# Retrieve saved personality
@router.get("/{result_id}")
def read_result(result_id: int):

    result = get_result(result_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Result not found"
        )

    return result

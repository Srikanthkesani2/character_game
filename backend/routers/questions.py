from fastapi import APIRouter
from data.quiz_data import get_public_questions

router = APIRouter(
    prefix="/questions",
    tags=["Questions"]
)


@router.get("/")
def get_questions():

    questions = get_public_questions()

    return {
        "total_questions": len(questions),
        "questions": questions
    }
from typing import Annotated
from pydantic import BaseModel, Field

AnswerChoice = Annotated[int, Field(ge=1, le=4)]

class AnswerSubmission(BaseModel):

    answers: list[AnswerChoice] = Field(
        min_length=15,
        max_length=15
    )
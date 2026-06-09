from fastapi import APIRouter

from app.api.schemas import (
    QuestionRequest,
    AnswerResponse
)

from app.api.dependencies import (
    answer_generator
)

router = APIRouter()


@router.post(
    "/ask",
    response_model=
        AnswerResponse
)
def ask_question(
    request: QuestionRequest
):

    result = (
        answer_generator.answer(
            request.question
        )
    )

    return result
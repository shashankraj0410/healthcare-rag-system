from asyncio.log import logger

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

    try:

        result = (
            answer_generator.answer(
                request.question,
                request.session_id
            )
        )
    
        return result
    
    except Exception as e:
    
        logger.error(
            f"Unhandled API error: {e}"
        )
    
        return {
    
            "question": request.question,
    
            "answer":
                (
                    "An unexpected error occurred."
                ),
    
            "detected_section": None,
    
            "sources": []
        }
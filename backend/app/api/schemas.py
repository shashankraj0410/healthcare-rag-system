from pydantic import BaseModel
from typing import List


class QuestionRequest(
    BaseModel
):
    session_id: str
    
    question: str


class SourceResponse(
    BaseModel
):
    entry_name: str
    section: str
    pages: str
    similarity: float


class AnswerResponse(
    BaseModel
):
    question: str
    answer: str
    detected_section: str | None
    sources: List[
        SourceResponse
    ]
from fastapi import APIRouter
from pydantic import BaseModel

from app.services import pdfRetrieveDocService
router = APIRouter()

class QuestionRequest(BaseModel):
    query: str

@router.post("/ask")
def ask_question(request: QuestionRequest):

    print(f"start asking question: {request.query}")
    worker = pdfRetrieveDocService.retrieve_pdf_and_answer()

    answer = worker.invoke({"question": request.query})

    return answer

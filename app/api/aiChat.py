from fastapi import APIRouter
from pydantic import BaseModel

from app.services import pdfRetrieveDocService
router = APIRouter()

class QuestionRequest(BaseModel):
    query: str

@router.post("/ask")
def askQuestion(request: QuestionRequest):

    print(f"start asking question: {request.query}")
    worker = pdfRetrieveDocService.retrievePdfAndAnswer()

    answer = worker.invoke({"question": request.query})

    return answer

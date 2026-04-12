from fastapi import APIRouter,UploadFile
from app.services import pdfIngestionService
router = APIRouter()

@router.post("/pdf")
async def importPdf(file: UploadFile):
    print("importing pdf")
    await pdfIngestionService.ingestPdfFile(file)
    print(file.filename)
from fastapi import APIRouter,UploadFile
from app.services import pdfIngestionService
router = APIRouter()

@router.post("/pdf")
async def import_pdf(file: UploadFile):
    print("importing pdf")
    await pdfIngestionService.ingest_pdf_file(file)
    print(file.filename)
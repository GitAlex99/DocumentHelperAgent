from fastapi import FastAPI
from app.api import pdf, aiChat

app= FastAPI()

app.include_router(pdf.router, prefix="/api/v1")
app.include_router(aiChat.router, prefix="/api/v1")
import inspect
import os
from dotenv import load_dotenv
from fastapi import UploadFile
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_text_splitters import CharacterTextSplitter, TextSplitter
from llama_cloud import AsyncLlamaCloud

load_dotenv()


async def ingest_pdf_file(file: UploadFile):

    client = AsyncLlamaCloud(api_key=os.environ["LLAMA_API_KEY"])
    print(inspect.signature(client.parsing.parse))

    contents = await file.read()

    file_obj = await client.files.create(
        file=(file.filename, contents, file.content_type),
        purpose="parse"
    )

    result = await client.parsing.parse(
        file_id=file_obj.id,
        tier="agentic",
        version="2026-01-08",
        expand=["markdown_full"],
    )

    text = result.markdown_full
    document = [Document(page_content=text)]

    text_splitter = CharacterTextSplitter(chunk_size=1000,chunk_overlap=0)
    texts = text_splitter.split_documents(document)

    embeddings = OpenAIEmbeddings()

    PineconeVectorStore.from_documents(texts,embeddings,index_name=os.environ["INDEX_NAME"])

    print("Finish")

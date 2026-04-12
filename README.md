# 📄 PDF Q&A API with FastAPI, Llama, and Pinecone

This project provides a backend service built with **FastAPI** that allows users to upload PDF documents and query their content using an AI-powered agent.

---

## 🚀 Features

### 📥 Upload PDF (`/pdf`)
Upload a PDF file which is:
- Parsed using Llama Cloud
- Converted into structured text (Markdown)
- Split into chunks
- Transformed into embeddings
- Stored in a vector database (Pinecone)

### ❓ Ask Questions (`/ask`)
Query the content of uploaded PDFs:
- Retrieves the most relevant chunks using a retriever
- Generates answers using an LLM based on retrieved context
- Supports queries across both current and previously uploaded documents

---

## 🧠 Architecture

The application follows a **RAG (Retrieval-Augmented Generation)** pattern:

1. **PDF Parsing**  
   PDFs are processed via Llama Cloud to extract textual content

2. **Chunking**  
   Text is split into smaller chunks for better semantic retrieval

3. **Embeddings**  
   Each chunk is converted into vector embeddings using OpenAI models

4. **Storage**  
   Embeddings are stored in Pinecone for efficient similarity search

5. **Retrieval + Generation**  
   When a user submits a query:
   - Relevant chunks are retrieved
   - An LLM generates an answer based only on the retrieved context

---

## 🛠️ Tech Stack

- FastAPI  
- LangChain  
- OpenAI (Embeddings + LLM)  
- Pinecone (Vector Database)  
- Llama Cloud (PDF parsing)  

---

## 📌 Notes

- The system retains previously uploaded documents, enabling cross-document querying  
- Retrieval is configured to return the top-k most relevant results  
- Answer quality depends on parsing accuracy and chunking strategy  

📄 PDF Q&A API with FastAPI, Llama, and Pinecone

This project provides a backend service built with FastAPI that allows users to upload PDF documents and query their content using an AI-powered agent.

🚀 Key Features
Upload PDF (/pdf)
Upload a PDF file which is:
parsed using Llama Cloud
converted into structured text (markdown)
split into chunks
transformed into embeddings
stored in a vector database (Pinecone)
Ask Questions (/ask)
Query the content of uploaded PDFs:
retrieves the most relevant chunks using a retriever
generates answers using an LLM based on retrieved context
supports queries across both current and previously uploaded documents
🧠 Architecture

The application follows a RAG (Retrieval-Augmented Generation) pattern:

PDF Parsing
PDFs are processed via Llama Cloud to extract textual content
Chunking
Text is split into smaller chunks for better semantic retrieval
Embeddings
Each chunk is converted into vector embeddings using OpenAI models
Storage
Embeddings are stored in Pinecone for efficient similarity search
Retrieval + Generation
When a user submits a query:
relevant chunks are retrieved
an LLM generates an answer based only on the retrieved context
🛠️ Tech Stack
FastAPI
LangChain
OpenAI (Embeddings + LLM)
Pinecone (Vector Database)
Llama Cloud (PDF parsing)

📌 Notes
The system retains previously uploaded documents, enabling cross-document querying
Retrieval is configured to return the top-k most relevant results
Answer quality depends on parsing accuracy and chunking strategy

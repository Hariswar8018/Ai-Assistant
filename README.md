<div align="center">

# AI Knowledge Assistant

**A production-ready Retrieval-Augmented Generation (RAG) API built for my AI Engineering Portfolio**

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-FF6F00?style=for-the-badge)](https://www.trychroma.com/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![uv](https://img.shields.io/badge/uv-Package_Manager-DE5FE9?style=for-the-badge)](https://docs.astral.sh/uv/)

</div>

---

## About This Project

This repository is part of **Ayusman Samasi's AI Engineering Portfolio**. It demonstrates end-to-end design, implementation, and DevOps optimization of a containerized **Retrieval-Augmented Generation (RAG)** service—from document ingestion and local vector embeddings to LLM-grounded question answering and CPU-only cloud deployment.

---

## System Architecture

```mermaid
flowchart LR
    subgraph Ingestion ["1. Document Ingestion"]
        PDF["PDF Documents"] --> Loader["PyPDF Loader"]
        Loader --> Splitter["Text Splitter"]
        Splitter --> Embed1["all-MiniLM-L6-v2"]
        Embed1 --> Chroma[("ChromaDB<br/>/app/data")]
    end

    subgraph Inference ["2. Online RAG Query"]
        User(["Client"]) -->|POST /chat| API["FastAPI + Uvicorn"]
        API --> Embed2["all-MiniLM-L6-v2"]
        Embed2 -->|Top-k Similarity| Chroma
        Chroma -->|Context Chunks| Prompt["LangChain Prompt"]
        Prompt --> Gemini["Google Gemini API"]
        Gemini -->|Grounded Answer| API
        API -->|JSON Response| User
    end
```

---

## Request Lifecycle

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant F as FastAPI (/chat)
    participant E as HuggingFace Embeddings
    participant V as ChromaDB
    participant G as Google Gemini

    C->>F: POST /chat { "question": "...", "k": 4 }
    F->>E: Encode query with all-MiniLM-L6-v2
    E-->>F: Query embedding vector
    F->>V: Similarity search (top k chunks)
    V-->>F: Relevant document chunks
    F->>G: Prompt with retrieved context + question
    G-->>F: Grounded response
    F-->>C: ChatResponse JSON
```

---

## Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **API & Server** | FastAPI, Uvicorn | High-performance async REST API |
| **Orchestration** | LangChain | RAG pipeline, prompt templates, text splitting |
| **LLM** | Google Gemini API (`langchain-google-genai`) | Grounded answer generation |
| **Embeddings** | Hugging Face `sentence-transformers/all-MiniLM-L6-v2` | Local CPU-friendly dense embeddings |
| **Vector Store** | ChromaDB (`langchain-chroma`) | Persistent local vector storage |
| **Packaging & Ops** | `uv`, Docker, Docker Compose | Reproducible builds & multi-stage containerization |

---

## DevOps & Cost Optimization

Designed for low-cost, CPU-only cloud instances (e.g., AWS EC2):

- **CPU-Only PyTorch**: Pinned `torch` to the official PyTorch CPU index (`https://download.pytorch.org/whl/cpu`) in `pyproject.toml`, stripping ~15 unnecessary NVIDIA/CUDA/Triton packages.
- **Multi-Stage Docker Build**: Separates `uv` dependency resolution from the `python:3.12-slim` runtime image and uses BuildKit cache mounts so download caches are never baked into image layers.
- **Persistent Volumes**: Preserves `./data` for ChromaDB and `hf_cache` for Hugging Face model weights across container restarts.
- **Single-Worker Footprint**: Configured Uvicorn with `--workers 1` to avoid duplicating the embedding model in RAM.

---

## Quickstart

### 1. Configure Environment

Create a `.env` file in the project root with your Google Gemini API key:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 2. Run with Docker Compose

```bash
docker compose up --build -d
```

### 3. Local Development (with `uv`)

```bash
uv sync --frozen
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Service welcome message |
| `GET` | `/health` | Health check (`{"status": "healthy"}`) |
| `POST` | `/chat` | Ask a question against the indexed knowledge base |

### Example `/chat` Request

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What is this knowledge base about?", "k": 4}'
```

---

<div align="center">
  <sub>Built by <strong>Ayusman Samasi</strong> — AI Engineering Portfolio</sub>
</div>


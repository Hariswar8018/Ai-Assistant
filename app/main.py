from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from app.schemas import ChatRequest, ChatResponse
from app.services.rag import RAGService


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.rag = RAGService()

    yield


app = FastAPI(
    title="AI Knowledge Assistant",
    description="Document question answering using RAG",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def root():
    return {
        "message": "AI Knowledge Assistant API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(body: ChatRequest, request: Request):

    rag = request.app.state.rag

    result = rag.generate(
        question=body.question,
        k=body.k
    )
    return result
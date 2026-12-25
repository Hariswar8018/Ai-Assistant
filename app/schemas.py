from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(min_length=1)
    k: int = Field(default=4, ge=1, le=10)


class Source(BaseModel):
    id: int
    title: str | None = None
    source: str | None = None
    page: int
    page_label: str | None = None


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]
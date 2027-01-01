from pydantic import BaseModel, Field

class QueryRequest(BaseModel):
    query: str = Field(min_length=3, max_length=1000, description="...")
    document_id: str | None = None

class DocumentUploadResponse(BaseModel):
    document_id: int
    file_name: str
    total_pages: int = Field(ge=1)
    total_chunks: int = Field(ge=1)

class Citation(BaseModel):
    page_number: int
    chunk_id: str
    matched_snippet: str

class QueryResponse(BaseModel):
    answer: str
    source_page: int | None = None
    citations: list[Citation] = Field(default_factory=list)
    confidence_score: float = Field(ge=0, le=1)
    latency_ms: float = Field(gt=0)

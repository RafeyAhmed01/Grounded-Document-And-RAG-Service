import time

from app.core.config import settings
from app.models.schemas import Citation, QueryResponse
from app.services.embedding import embed_texts
from app.services.vector_store import search
from app.core.config import FALLBACK_MESSAGE
from app.services.llm import generate_answer

def answer_question(question: str) -> QueryResponse:
    start = time.perf_counter()
    vectors = embed_texts([question], "RETRIEVAL_QUERY")
    vector = vectors[0]
    results = search(vector)
    top_score = results[0]['score'] if results else 0.0
    if top_score < settings.similarity_threshold:
        end = time.perf_counter()
        return QueryResponse(
            answer=FALLBACK_MESSAGE,
            source_page=None,
            citations=[],
            confidence_score=top_score,
            latency_ms=round((end - start) * 1000, 2)
        )
    citations = []
    for result in results:
        if result['score'] > settings.similarity_threshold:
            citations.append(Citation(chunk_id=result['chunk_id'], page_number=result['page_number'], matched_snippet=result['text'][0:200]))
    end = time.perf_counter()
    list_of_chunks = [result["text"] for result in results]
    return QueryResponse(
        answer=generate_answer(question=question, list_of_chunk_texts=list_of_chunks),
        source_page=results[0]['page_number'],
        citations=citations,
        confidence_score=top_score,
        latency_ms=round((end - start) * 1000, 2)
    )

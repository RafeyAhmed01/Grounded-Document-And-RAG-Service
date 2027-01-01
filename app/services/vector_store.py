from qdrant_client import QdrantClient, models
from qdrant_client.models import PointStruct

from app.core.config import settings

client = QdrantClient(settings.qdrant_url)

# def ensure_collection():
#     if not client.collection_exists(collection_name=settings.collection_name):
#         client.create_collection(
#             collection_name=settings.collection_name,
#             vectors_config=models.VectorParams(
#             size=settings.embedding_dimension,
#             distance=models.Distance.COSINE
#         ),
#     )

# def store_chunks(chunks: list[dict], vectors: list[list[float]]) -> int:
#     points = []
#     for chunk, vector in zip(chunks, vectors):
#         payload = {"page_number": chunk['page_number'], "text": chunk['text']}
#         points.append(PointStruct(id=chunk['chunk_id'], vector=vector, payload=payload))
#     client.upsert(
#         collection_name=settings.collection_name,
#         points=points
#     )
#     return len(points)

def search(vector: list[float], matches: int = 3) -> list[dict]:
    response = client.query_points(collection_name=settings.collection_name, query=vector, limit=matches)
    data = []
    for point in response.points:
        match = {"chunk_id": point.id, "score": point.score, "page_number": point.payload['page_number'], "text": point.payload['text']}
        data.append(match)
    return data

# app/main.py
import uuid
import json
from fastapi import FastAPI
from app.config import settings
from app.schemas import QueryRequest, PathFinderResponse, RecommendationItem
from app.vector_engine import vector_manager
from app.cache import cache_layer

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Modular production-grade RAG pipeline matching students to global academic pathways."
)

@app.get("/health", tags=["Infrastructure"])
async def health_check():
    return {"status": "healthy", "version": settings.VERSION}

@app.post("/api/v1/predict", response_model=PathFinderResponse, tags=["Core AI"])
async def generate_pathways(payload: QueryRequest):
    query_id = str(uuid.uuid4())
    
    # Generate unified cache key
    cache_key = f"cache:predict:{hash(payload.student_profile)}:{payload.preferred_country}:{payload.top_k}"
    
    # Cache layer interaction
    cached_hit = cache_layer.get(cache_key)
    if cached_hit:
        cached_data = json.loads(cached_hit)
        cached_data["cached"] = True
        return cached_data

    # Vector DB retrieval
    retrieved_docs = vector_manager.search_context(
        query=payload.student_profile,
        top_k=payload.top_k,
        country_filter=payload.preferred_country
    )

    recommendations = []
    for doc in retrieved_docs:
        recommendations.append(
            RecommendationItem(
                id=doc.metadata.get("id"),
                title=doc.metadata.get("title"),
                context_excerpt=doc.page_content[:150] + "...",
                metadata=doc.metadata
            )
        )

    # Synthesis Simulation
    llm_synthesis = (
        f"Processed query. Found {len(retrieved_docs)} matches. "
        f"Top choice: {recommendations[0].title if recommendations else 'None'}."
    )

    response_payload = PathFinderResponse(
        query_id=query_id,
        cached=False,
        recommendations=recommendations,
        llm_synthesis=llm_synthesis
    )

    # Cache output serialized payload
    cache_layer.setex(cache_key, settings.CACHE_DEFAULT_TTL, response_payload.json())

    return response_payload

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
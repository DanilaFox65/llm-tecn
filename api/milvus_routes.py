from fastapi import APIRouter
from pydantic import BaseModel
from services.milvus_service import search_vectors

router = APIRouter()

class SearchRequest(BaseModel):
    vector: list
    top_k: int = 5

@router.post("/search")
def search_endpoint(request: SearchRequest):
    results = search_vectors(request.vector, request.top_k)
    return {"results": results}

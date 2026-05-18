from fastapi import APIRouter
from schemas.query import QueryRequest
from services.qdrant import search_embeddings
from services.query import answer_question

router = APIRouter()

@router.post("/query")
async def query(request: QueryRequest):
    chunks = await search_embeddings(request.question)
    answer = await answer_question(request.question, chunks)
    return {"answer": answer}
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from langchain.schema import Document

from services.embedder import get_embeddings
from config.pinecone_config import init_pinecone
from services.pinecone_client import query_pinecone

app = FastAPI()

index = init_pinecone()

class QueryRequest(BaseModel):
    query: str
    top_k: int = 3

class ChunkResult(BaseModel):
    text: str
    score: float

class QueryResponse(BaseModel):
    results: List[ChunkResult]

@app.post("/query", response_model=QueryResponse)
async def query_faq(request: QueryRequest):
    try:
        query_doc = Document(page_content=request.query)

        query_embedding = get_embeddings([query_doc])[0]

        results = query_pinecone(index, query_embedding, top_k=request.top_k)

        formatted = [
            ChunkResult(
                text=match["metadata"].get("text", ""),
                score=match["score"]
            )
            for match in results["matches"]
        ]

        return QueryResponse(results=formatted)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

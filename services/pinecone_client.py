import uuid
from tqdm import tqdm

def upsert_embeddings(index, documents, embeddings, batch_size=100):
    """
    Upserts document embeddings into Pinecone with proper metadata.
    
    Args:
        index: Pinecone index object
        documents: List[Document] with page_content and metadata
        embeddings: List of embedding vectors
        batch_size: Batch size for upsert
    """
    vectors = []

    for i, doc in enumerate(documents):
        vectors.append({
            "id": str(uuid.uuid4()),
            "values": embeddings[i],
            "metadata": {
                "source": doc.metadata.get("source", "unknown"),
                "chunk_id": doc.metadata.get("chunk_id", i),
                "text": doc.page_content[:1000]  # Optional: for traceability/debug
            }
        })

    for i in tqdm(range(0, len(vectors), batch_size), desc="🔼 Uploading embeddings"):
        batch = vectors[i:i + batch_size]
        index.upsert(batch)

def query_pinecone(index, vector, top_k=3):
    """
    Query Pinecone with a vector and return top_k most similar results.
    """
    response = index.query(
        vector=vector,
        top_k=top_k,
        include_metadata=True
    )
    return response
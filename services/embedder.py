from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embeddings(text_chunks: list[str]) -> list[list[float]]:
    texts = [doc.page_content for doc in text_chunks]
    return model.encode(texts).tolist()

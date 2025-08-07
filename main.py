import logging
from config.pinecone_config import init_pinecone
from services.chunker import chunk_text
from services.embedder import get_embeddings
from services.pinecone_client import upsert_embeddings

logging.basicConfig(level=logging.INFO)

def load_faq_file(path="data/faqs.txt"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        logging.error(f"FAQ file not found at {path}")
        raise

def main():
    logging.info("🔁 Initializing Pinecone...")
    index = init_pinecone()

    logging.info("📄 Loading FAQ...")
    text = load_faq_file()

    logging.info("🧩 Splitting text...")
    chunks = chunk_text(text)

    if not chunks:
        logging.warning("No chunks generated. Exiting.")
        return

    logging.info(f"🔍 Generating embeddings for {len(chunks)} chunks...")
    embeddings = get_embeddings(chunks)

    if not embeddings:
        logging.warning("No embeddings generated. Exiting.")
        return

    logging.info("📤 Uploading to Pinecone...")
    upsert_embeddings(index, chunks, embeddings)

    logging.info("✅ All done.")

if __name__ == "__main__":
    main()

# from config.pinecone_config import init_pinecone
# from services.chunker import chunk_text
# from services.embedder import get_embeddings
# from services.pinecone_client import upsert_embeddings

# def load_faq_file(path="data/faqs.txt"):
#     with open(path, "r", encoding="utf-8") as f:
#         return f.read()

# def main():
#     print("🔁 Initializing Pinecone...")
#     index = init_pinecone()

#     print("📄 Loading FAQ...")
#     text = load_faq_file()

#     print("🧩 Splitting text...")
#     chunks = chunk_text(text)

#     print(f"🔍 Generating embeddings for {len(chunks)} chunks...")
#     embeddings = get_embeddings(chunks)

#     print("📤 Uploading to Pinecone...")
#     upsert_embeddings(index, chunks, embeddings)

#     print("✅ All done.")

# if __name__ == "__main__":
#     main()

import os
import logging
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENV = os.getenv("PINECONE_ENVIRONMENT")
INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")

def init_pinecone():
    if not all([PINECONE_API_KEY, PINECONE_ENV, INDEX_NAME]):
        raise EnvironmentError("Missing one or more required Pinecone env variables.")

    logging.info("🔐Connecting to Pinecone...")
    pc = Pinecone(api_key=PINECONE_API_KEY)

    if INDEX_NAME not in pc.list_indexes().names():
        logging.info(f"📦 Creating Pinecone index: {INDEX_NAME}")
        pc.create_index(
            name=INDEX_NAME,
            dimension=384,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region=PINECONE_ENV)
        )
    else:
        logging.info(f"✅ Using existing Pinecone index: {INDEX_NAME}")

    return pc.Index(INDEX_NAME)

# import os
# from dotenv import load_dotenv
# from pinecone import Pinecone, ServerlessSpec

# load_dotenv()

# PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
# PINECONE_ENV = os.getenv("PINECONE_ENVIRONMENT")  # e.g., 'us-west-2'
# INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")

# def init_pinecone():
#     pc = Pinecone(api_key=PINECONE_API_KEY)

#     # Check if index exists
#     if INDEX_NAME not in pc.list_indexes().names():
#         pc.create_index(
#             name=INDEX_NAME,
#             dimension=1536,
#             metric="cosine",  # or "euclidean" based on your need
#             spec=ServerlessSpec(
#                 cloud="aws",  # or "gcp" if you're using Google Cloud
#                 region=PINECONE_ENV
#             )
#         )

#     return pc.Index(INDEX_NAME)

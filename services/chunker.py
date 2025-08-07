from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
import logging
import os

def chunk_text(text, source="shopEZ_faq.txt", chunk_size=500, overlap=50):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Input text must be a non-empty string.")

    source = os.path.basename(source)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap
    )
    chunks = splitter.split_text(text)

    documents = [
        Document(page_content=chunk, metadata={"source": source, "chunk_id": i})
        for i, chunk in enumerate(chunks)
    ]

    logging.info(f"Created {len(documents)} document chunks.")
    return documents


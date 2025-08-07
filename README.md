# 🧠 ShopEZ Buyer Assistant (FastAPI + Pinecone)

This is a Python microservice that powers intelligent query responses for ShopEZ's FAQ system using FastAPI, OpenAI Embeddings, and Pinecone vector search.

---

## 🚀 Features

- FastAPI-based query endpoint (`/query`)
- Embedding generation using OpenAI
- Vector similarity search using Pinecone
- LangChain `Document` support
- Designed for integration with MERN frontend

---

## 📁 Project Structure

```

/api
├── fastapi\_server.py       # FastAPI application
/services
├── embedder.py             # Embedding generation logic
└── pinecone\_client.py      # Pinecone query + upsert functions
/config
└── pinecone\_config.py      # Pinecone index setup

````

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/shopez-faq-backend.git
cd shopez-faq-backend
````

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```
OPENAI_API_KEY=your-openai-key
PINECONE_API_KEY=your-pinecone-key
PINECONE_ENV=your-pinecone-environment
PINECONE_INDEX_NAME=faq-index
```

---

## 🧪 Run the Server

```bash
uvicorn api.fastapi_server:app --reload
```

Server runs at: [http://localhost:8000](http://localhost:8000)

---

## 📬 Sample Query

POST `/query`

```json
{
  "query": "How do I place an order on ShopEZ?",
  "top_k": 3
}
```

---
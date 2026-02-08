import numpy as np
from .openai_client import client, EMBED_MODEL
from .tools import get_todos

def embed(texts):
    resp = client.embeddings.create(
        model=EMBED_MODEL,
        input=texts
    )
    return np.array([d.embedding for d in resp.data])

def retrieve(query: str, k: int = 3):
    todos = get_todos()
    if not todos:
        return []

    todo_texts = [t["title"] for t in todos]
    todo_embs = embed(todo_texts)
    q_emb = embed([query])[0]

    sims = todo_embs @ q_emb
    top_idx = sims.argsort()[-k:][::-1]
    return [todos[i] for i in top_idx]

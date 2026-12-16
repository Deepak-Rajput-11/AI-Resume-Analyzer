import os

model = None


def calculate_semantic_similarity(resume_text, jd_text):

    global model

    # Disable semantic similarity on limited-memory deployments
    if os.getenv("DISABLE_SEMANTIC_SIMILARITY") == "1":
        return None

    if model is None:
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer("all-MiniLM-L6-v2")

    from sklearn.metrics.pairwise import cosine_similarity

    embeddings = model.encode([resume_text, jd_text])

    similarity = cosine_similarity(embeddings[0:1], embeddings[1:2])

    return round(float(similarity[0][0]) * 100, 2)

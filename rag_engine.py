from sentence_transformers import SentenceTransformer
import numpy as np


class RAGEngine:

    def __init__(self, model_name="all-MiniLM-L6-v2"):

        self.model = SentenceTransformer(model_name)

        self.chunks = []
        self.embeddings = None

    def create_embeddings(self, chunks):

        self.chunks = chunks

        texts = [chunk["text"] for chunk in chunks]

        self.embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return self.embeddings

    def retrieve(self, query, top_k=3):

        if self.embeddings is None or len(self.chunks) == 0:
            return []

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        similarities = np.dot(
            self.embeddings,
            query_embedding[0]
        )

        top_indices = np.argsort(similarities)[::-1][:top_k]

        results = []

        for index in top_indices:

            results.append({
                "page": self.chunks[index]["page"],
                "text": self.chunks[index]["text"],
                "similarity": float(similarities[index])
            })

        return results
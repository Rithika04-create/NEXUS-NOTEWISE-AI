import pandas as pd

from pdf_processor import PDFProcessor


# =====================================================
# NEXUS NOTEWISE AI | RETRIEVAL EVALUATION
# =====================================================

class RetrievalEvaluator:

    def __init__(self, rag_engine):
        self.rag_engine = rag_engine

    def evaluate(self, questions, top_k=3):

        results = []

        for question in questions:

            retrieved = self.rag_engine.retrieve(
                question,
                top_k=top_k
            )

            for rank, passage in enumerate(retrieved, start=1):

                results.append({
                    "Question": question,
                    "Rank": rank,
                    "Page": passage["page"],
                    "Similarity Score": round(
                        passage["similarity"], 4
                    ),
                    "Retrieved Text": passage["text"]
                })

        return pd.DataFrame(results)


def compare_chunk_sizes(
    documents,
    rag_engine,
    questions,
    chunk_sizes=(300, 500)
):

    processor = PDFProcessor("")
    comparison_results = []

    for size in chunk_sizes:

        chunks = processor.create_chunks(
            documents,
            chunk_size=size,
            overlap=100
        )

        rag_engine.create_embeddings(chunks)

        successful_retrievals = 0
        total_similarity = 0
        retrieval_count = 0

        for question in questions:

            retrieved = rag_engine.retrieve(
                question,
                top_k=3
            )

            if retrieved:

                successful_retrievals += 1

                total_similarity += retrieved[0]["similarity"]
                retrieval_count += 1

        average_similarity = (
            total_similarity / retrieval_count
            if retrieval_count else 0
        )

        comparison_results.append({
            "Chunk Size": size,
            "Total Chunks": len(chunks),
            "Questions Tested": len(questions),
            "Successful Retrievals": successful_retrievals,
            "Average Similarity": round(
                average_similarity, 4
            )
        })

    return pd.DataFrame(comparison_results)
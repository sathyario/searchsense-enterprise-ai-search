"""
Hybrid Retrieval: BM25 + Vector Search with RRF score fusion.
BM25 handles exact keyword/SKU matches.
Vector search handles semantic similarity via fine-tuned BGE embeddings.
RRF (Reciprocal Rank Fusion) merges both rankings into a single score.
"""

"""
BGE Embedding Fine-tuning Pipeline.

Training data: curated positive/negative product pairs.
Negative pairs: accessories, replacement parts (commonly confused with main products).
Result: eliminated irrelevant accessory matches on ambiguous queries.

Training approach: contrastive learning with hard negatives.
"""

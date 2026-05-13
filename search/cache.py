"""
Multi-layer cache:
  L1: In-memory (LRU, per-instance)
  L2: Redis (shared across instances, TTL-based)
Result: 40-50% reduction in end-to-end search latency.
"""

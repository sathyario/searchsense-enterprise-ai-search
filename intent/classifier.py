"""
Intent Classification — routes queries to one of 3 flows:
  product_search    → Flow 1: Hybrid product search (BM25 + Vector + reranking)
  knowledge_query   → Flow 2: Private data RAG (warranty, returns, specs, FAQ)
  campaign_creation → Flow 3: Agentic campaign creation (LangGraph multi-step)
"""

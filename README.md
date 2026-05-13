# 🔍 SearchSense — Enterprise AI Search Platform

> Production-grade enterprise AI search platform indexing **1M+ products** across 2 enterprise e-commerce sites. Replaces a costly legacy industrial search tool with a fully semantic, agentic, and customizable search experience powered by hybrid retrieval, fine-tuned embeddings, and LangGraph-driven agentic flows.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph INPUT["🔎 Query Input"]
        A1[User Search Query]
        A2[Campaign Creation Request]
    end

    subgraph INTENT["🧠 Intent Classification Layer"]
        B1[LLM Intent Classifier]
        B2{Intent Type?}
    end

    subgraph SEARCH_FLOW["🔍 Flow 1 — Hybrid Product Search RAG"]
        C1[Query Preprocessing\nSpell Correct + Expand]
        C2[BGE Embedding\nFine-tuned on Product Domain]

        subgraph HYBRID["Hybrid Retrieval"]
            C3[BM25 Keyword Search]
            C4[Vector Semantic Search]
        end

        C5[Score Fusion\nRRF Reciprocal Rank Fusion]
        C6[Cross-Encoder Reranker\nBusiness-Aware Ranking]

        subgraph CACHE["Multi-Layer Cache"]
            C7[L1 In-Memory Cache]
            C8[L2 Redis Cache]
        end

        C9[Results Assembly\nProduct Cards + Metadata]
    end

    subgraph PRIVATE_RAG["📚 Flow 2 — Private Data RAG\nProduct Knowledge Base"]
        D1[Query Embedding]
        D2[(OpenSearch\nVector Index)]
        D3[Private KB Sources\nWarranty Docs\nReturn Policy\nProduct Specs\nCompatibility Guide\nSize Charts\nInstallation Guides]
        D4[BGE Reranker]
        D5[Grounded Answer\nGPT-4.1]
    end

    subgraph CAMPAIGN_AGENT["🎯 Flow 3 — Agentic Campaign Creation\nLangGraph Agent"]
        E1[Campaign Brief Input]
        E2[Product Discovery Agent\nSearch + Filter Relevant Products]
        E3[Content Strategy Agent\nPlan Campaign Structure]
        E4[Copywriting Agent\nGenerate Campaign Copy]
        E5[Asset Assembly Agent\nBuild Page Structure]
        E6[Review + Publish\nHuman Approval]
    end

    subgraph INFRA["⚙️ Infrastructure"]
        F1[(OpenSearch Cluster\n1M+ Products)]
        F2[Shopify API]
        F3[BigCommerce API]
        F4[PostgreSQL\nProduct Metadata]
        F5[Redis Cache]
        F6[AWS AppRunner\nFastAPI Service]
    end

    A1 --> B1
    A2 --> B1
    B1 --> B2

    B2 -->|product_search| C1
    C1 --> C2
    C2 --> HYBRID
    C3 & C4 --> C5
    C5 --> C6
    C6 --> CACHE
    C7 & C8 --> C9

    B2 -->|knowledge_query\nwarranty / policy / specs| D1
    D1 --> D2
    D3 --> D2
    D2 --> D4
    D4 --> D5

    B2 -->|campaign_creation| E1
    E1 --> E2
    E2 --> E3
    E3 --> E4
    E4 --> E5
    E5 --> E6

    C9 & D5 & E6 --> INFRA

    style INPUT fill:#1e3a5f,color:#fff
    style INTENT fill:#2d4a22,color:#fff
    style SEARCH_FLOW fill:#4a2222,color:#fff
    style PRIVATE_RAG fill:#2a2a4a,color:#fff
    style CAMPAIGN_AGENT fill:#4a3a00,color:#fff
    style INFRA fill:#1a3a3a,color:#fff
```

---

## 🔀 Three Flows — Chosen by Intent Classification

### Flow 1 — 🔍 Hybrid Product Search (RAG)
Triggered for standard product search queries. Uses fine-tuned BGE embeddings trained on curated product pairs to eliminate accessory / replacement mismatch.

```
Query → Intent: "product_search"
      → Spell correction + query expansion
      → BGE embedding (fine-tuned, domain-specific)
      → Parallel retrieval:
          ├── BM25 (keyword exact match)
          └── Vector Search (semantic similarity)
      → RRF score fusion
      → Cross-encoder business-aware reranking
      → Multi-layer cache check (L1 → L2 Redis)
      → Return ranked product list
```

**BGE Fine-tuning Details:**
- Trained on curated positive/negative pairs from product catalog
- Negative pairs: accessories, replacement parts (commonly confused)
- Result: eliminated irrelevant accessory matches on ambiguous queries

---

### Flow 2 — 📚 Private Data RAG (Product Knowledge Base)
Triggered when the query asks for product information that requires **deep knowledge** — warranty, returns, installation, compatibility.

```
Query → Intent: "knowledge_query"
      → Embed query
      → Search private OpenSearch KB (vector + BM25)
      → Sources: [Warranty Docs, Return Policy, Product Specs,
                  Compatibility Guide, Size Charts, Installation Guides]
      → Cross-encoder reranking for precision
      → GPT-4.1 generates grounded, citation-backed answer
      → Returned inline with product search results
```

**Private Knowledge Sources:**
| Source | Content |
|---|---|
| Warranty Docs | Brand warranty periods, claim procedures |
| Return & Refund Policy | Return windows, condition requirements |
| Product Specifications | Technical specs, dimensions, compatibility |
| Size & Fit Guides | Apparel / footwear sizing charts |
| Installation Guides | Setup instructions, requirements |
| Compatibility Guides | Part compatibility matrices |

---

### Flow 3 — 🎯 Agentic Campaign Creation (LangGraph)
Triggered when a merchandiser requests a new **campaign page** — promotional, seasonal, or product category campaigns. A multi-step LangGraph agent handles the full creation pipeline.

```
Request → Intent: "campaign_creation"
        → Campaign Brief (product category, theme, target)
        → Product Discovery Agent
            └── Searches catalog, filters by relevance, availability
        → Content Strategy Agent
            └── Plans page structure, sections, CTAs
        → Copywriting Agent
            └── Generates headlines, descriptions, SEO copy
        → Asset Assembly Agent
            └── Builds complete page structure + product grid
        → Human review → Publish
```

**Campaign Agent — LangGraph Node Flow:**
```mermaid
flowchart LR
    START([Start]) --> PDA[Product\nDiscovery Agent]
    PDA --> CSA[Content\nStrategy Agent]
    CSA --> CWA[Copywriting\nAgent]
    CWA --> AAA[Asset Assembly\nAgent]
    AAA --> REVIEW{Human\nReview}
    REVIEW -->|Revise| CWA
    REVIEW -->|Approve| PUB([Publish Campaign])
```

---

## 🏪 E-Commerce Platform Integrations

| Platform | Integration | Purpose |
|---|---|---|
| **Shopify** | REST API | Product catalog sync, real-time inventory |
| **BigCommerce** | REST API | Product catalog sync, pricing data |
| **OpenSearch** | Direct cluster | 1M+ products indexed, hybrid search |

---

## ⚡ Performance Highlights

| Metric | Result |
|---|---|
| Products Indexed | 1M+ across 2 enterprise sites |
| Search Latency Reduction | 40–50% via multi-layer caching |
| Irrelevant Match Elimination | Achieved via BGE fine-tuning on domain pairs |
| AWS Cost Reduction | 44% production cost savings via FinOps |
| Cache Strategy | L1 in-memory → L2 Redis (tiered lookup) |

---

## 🧑‍💻 Tech Stack

| Layer | Technology |
|---|---|
| Search Engine | OpenSearch (vector + BM25 hybrid) |
| Embeddings | BGE (fine-tuned on product domain) |
| Reranking | Cross-Encoder (business-aware) |
| Orchestration | LangGraph (campaign agent flow) |
| LLMs | Azure GPT-4.1 (RAG answers + campaign copy) |
| Cache | L1 In-Memory + L2 Redis |
| Backend | FastAPI, Python |
| Integrations | Shopify API, BigCommerce API |
| Infra | AWS (AppRunner, EC2, S3, Lambda, CloudWatch), Docker, GitHub Actions |
| Monitoring | New Relic, AWS CloudWatch |

---

## 📁 Repository Structure

```
searchsense/
├── search/
│   ├── hybrid_retriever.py       # BM25 + Vector fusion
│   ├── reranker.py               # Cross-encoder business ranking
│   ├── query_processor.py        # Spell correct + expansion
│   └── cache.py                  # L1 + L2 Redis cache layer
├── embeddings/
│   ├── bge_finetune.py           # BGE fine-tuning pipeline
│   ├── training_data.py          # Positive/negative pair builder
│   └── embed_service.py          # Embedding inference service
├── rag/
│   ├── private_kb_indexer.py     # Ingest warranty, policy, spec docs
│   ├── retriever.py              # Private KB retrieval
│   └── answer_generator.py       # GPT-4.1 grounded answer gen
├── agents/
│   ├── campaign_graph.py         # LangGraph campaign creation graph
│   ├── product_discovery.py      # Product search agent node
│   ├── content_strategy.py       # Campaign structure agent node
│   ├── copywriter.py             # Copy generation agent node
│   └── asset_assembler.py        # Page assembly agent node
├── intent/
│   └── classifier.py             # Route to search / RAG / campaign
├── integrations/
│   ├── shopify_sync.py
│   └── bigcommerce_sync.py
├── indexing/
│   └── opensearch_indexer.py     # Product indexing pipeline
├── api/
│   └── main.py                   # FastAPI endpoints
├── infra/
│   └── aws_config/               # AppRunner, CloudWatch configs
└── README.md
```

---

## ✅ Key Achievements

- 🏆 **POC → Flagship Product** — search prototype directly became SearchSense, now a core company product
- 📦 **1M+ products** indexed across 2 enterprise clients on OpenSearch
- 🧠 **BGE fine-tuning** on domain-specific positive/negative pairs — eliminated irrelevant accessory matches
- ⚡ **40–50% latency reduction** via L1 in-memory + L2 Redis multi-layer cache
- 🤖 **Campaign creation agent** — LangGraph multi-step agent automates end-to-end campaign page creation
- 💰 **44% AWS cost reduction** via FinOps right-sizing across all environments

---

## 🚀 Setup

```bash
git clone https://github.com/yourusername/searchsense
cd searchsense
pip install -r requirements.txt
cp .env.example .env   # Add OpenSearch, Redis, AWS, LLM API keys
docker-compose up
```

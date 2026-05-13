"""
LangGraph Campaign Creation Agent — Flow 3.

Multi-step agent pipeline:
  Node 1: Product Discovery Agent  → search + filter relevant products
  Node 2: Content Strategy Agent   → plan campaign structure + sections
  Node 3: Copywriting Agent        → generate headlines, descriptions, SEO copy
  Node 4: Asset Assembly Agent     → build complete page structure + product grid
  Node 5: Human Review             → approval before publish

Triggered by intent: campaign_creation
"""
from langgraph.graph import StateGraph, END
from typing import TypedDict, Optional, List

class CampaignState(TypedDict):
    brief: str
    theme: Optional[str]
    target_products: Optional[List[dict]]
    content_strategy: Optional[dict]
    copy: Optional[dict]
    page_structure: Optional[dict]
    approved: Optional[bool]

def build_campaign_graph():
    graph = StateGraph(CampaignState)
    graph.add_node("product_discovery", product_discovery_node)
    graph.add_node("content_strategy", content_strategy_node)
    graph.add_node("copywriter", copywriter_node)
    graph.add_node("asset_assembler", asset_assembler_node)
    graph.set_entry_point("product_discovery")
    graph.add_edge("product_discovery", "content_strategy")
    graph.add_edge("content_strategy", "copywriter")
    graph.add_edge("copywriter", "asset_assembler")
    return graph.compile(interrupt_before=["human_review"])

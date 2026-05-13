"""FastAPI search service — handles product search, RAG, and campaign creation."""
from fastapi import FastAPI
app = FastAPI(title="SearchSense API")

@app.get("/search")
async def search(q: str, tenant: str):
    """Main search endpoint — intent classified, routed to correct flow."""
    pass

@app.post("/campaign")
async def create_campaign(brief: dict, tenant: str):
    """Campaign creation endpoint — triggers LangGraph campaign agent."""
    pass

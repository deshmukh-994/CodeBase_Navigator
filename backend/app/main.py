from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import routes_analysis, routes_refactor, routes_tracing, routes_graph

app = FastAPI(
    title="Code Intel Suite",
    version="1.0.0",
    description=(
        "Real-world style service for codebase analysis, refactor planning, "
        "bug localization, knowledge graph export, and runtime tracing."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_analysis.router, prefix="/analysis", tags=["analysis"])
app.include_router(routes_refactor.router, prefix="/refactor", tags=["refactor"])
app.include_router(routes_tracing.router, prefix="/tracing", tags=["tracing"])
app.include_router(routes_graph.router, prefix="/graph", tags=["graph"])


@app.get("/health", tags=["meta"])
async def health() -> dict:
    return {"status": "ok"}

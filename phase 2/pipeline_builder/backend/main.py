"""
FastAPI backend for the pipeline builder. Two endpoints:
  POST /validate - checks a graph's shape, returns errors if any.
  POST /run      - validates, then executes at k=5,10,15,20 and returns
                   per-k hit counts (+ per-question results).

Run with: uv run uvicorn main:app --reload --port 8000
(from this directory, phase 2/pipeline_builder/backend/)
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from engine import validate_graph, run_pipeline

app = FastAPI(title="RAG Pipeline Builder")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Graph(BaseModel):
    nodes: list[dict]
    edges: list[dict]
    mode: str = "retrieval_only"


@app.post("/validate")
def validate(graph: Graph):
    errors = validate_graph(graph.nodes, graph.edges)
    return {"valid": len(errors) == 0, "errors": errors}


@app.post("/run")
def run(graph: Graph):
    errors = validate_graph(graph.nodes, graph.edges)
    if errors:
        return {"error": "Invalid graph", "details": errors}
    results = run_pipeline(graph.nodes, graph.edges, graph.mode)
    return {"results": {str(k): v for k, v in results.items()}}

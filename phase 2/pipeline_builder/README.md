# Pipeline Builder

A visual, drag-and-drop composer for this project's retrieval pipelines — instead of
picking a configuration via `main.py`'s CLI flags, build one on a canvas by connecting
nodes, then run it across k=5/10/15/20 against the full 57-question golden set.

## Nodes

| Node | Input | Output |
|---|---|---|
| **Query** | none | text (multiple Query nodes allowed) |
| **HyDE** | 1, from a Query | text (a fabricated hypothetical answer) |
| **Embedding Search** | 1, from a Query or HyDE | rank |
| **BM25 Search** | 1, from a Query or HyDE | rank |
| **Rerank** | 1, from anything that outputs rank | rank |
| **RRF** | 1+, from anything that outputs rank | rank |
| **Generator** | 1, from anything that outputs rank | — (exactly one Generator required per graph) |

The backend enforces these rules exactly (connection-type checks, single-Generator
requirement, cycle detection) and rejects an invalid graph before running anything.

## Running it

```bash
# terminal 1 - backend
cd "phase 2/pipeline_builder/backend"
uv run uvicorn main:app --port 8000

# terminal 2 - frontend (serves the static page; needed so fetch() isn't blocked
# by file:// origin restrictions)
cd "phase 2/pipeline_builder/frontend"
python -m http.server 8080
```

Open `http://127.0.0.1:8080` in a browser, drag nodes from the left palette onto the
canvas, connect them, pick a mode (retrieval-only is free; LLM generation calls the real
OpenAI API 228 times per run and costs money), and click **Run**.

## How it executes

The backend doesn't reinterpret the graph with new logic — it recursively constructs
this project's existing classes (`EmbeddingIndex`, `BM25Index`, `RRFIndex`,
`RerankedIndex`) so that a graph edge "A → B" becomes "B's constructor is handed A's
constructed object." The only new piece is a thin wrapper that lets an Embedding/BM25
node search using a transformed query (identity for a Query input, or
`generate_hypothetical_answer()` for a HyDE input). This was verified directly: executing
a Query→Embedding/BM25→RRF→Generator graph through the engine reproduces `main.py --rrf`'s
already-committed 43/49/51/51 result at k=5/10/15/20 exactly.

## Known limitation

The backend engine is verified correct (see above). The drag-and-drop **UI itself has
not been tested in a real browser** as of this writing — in particular, whether the
underlying graph library (Drawflow) actually accepts 3+ connections into RRF's single
declared input port (needed for the "RRF takes unlimited inputs" rule) is unconfirmed.

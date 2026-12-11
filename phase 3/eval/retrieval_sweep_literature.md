# Retrieval sweep - literature corpus, original chunking (57 questions, 501 chunks)

| Mode | k=5 full / any | k=10 full / any | k=15 full / any | k=20 full / any |
|---|---|---|---|---|
| Embedding-only | 17/57 / 20/57 | 23/57 / 26/57 | 28/57 / 32/57 | 29/57 / 35/57 |
| BM25-only | 12/57 / 16/57 | 17/57 / 21/57 | 22/57 / 26/57 | 27/57 / 32/57 |
| RRF(BM25+Embedding) | 19/57 / 21/57 | 24/57 / 28/57 | 28/57 / 33/57 | 29/57 / 35/57 |
| Reranked(RRF base) | 15/57 / 21/57 | 17/57 / 24/57 | 21/57 / 25/57 | 28/57 / 33/57 |
| HyDE | 18/57 / 23/57 | 23/57 / 27/57 | 25/57 / 28/57 | 27/57 / 29/57 |
| Meta-RRF(RRF+Reranked-RRF) | 17/57 / 20/57 | 20/57 / 26/57 | 24/57 / 30/57 | 29/57 / 34/57 |
| RRF(Reranked-Embedding,Reranked-BM25) | 16/57 / 20/57 | 18/57 / 22/57 | 25/57 / 30/57 | 28/57 / 34/57 |
| RRF(HyDE,BM25) | 22/57 / 24/57 | 28/57 / 31/57 | 32/57 / 35/57 | 33/57 / 37/57 |
| RRF(Embedding,BM25,HyDE,BM25-HyDE) | 21/57 / 22/57 | 29/57 / 33/57 | 31/57 / 36/57 | 33/57 / 39/57 |
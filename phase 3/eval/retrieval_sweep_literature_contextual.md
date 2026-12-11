# Retrieval sweep - literature corpus, contextual chunking (57 questions, 286 chunks)

| Mode | k=5 full / any | k=10 full / any | k=15 full / any | k=20 full / any |
|---|---|---|---|---|
| Embedding-only | 32/57 / 35/57 | 42/57 / 44/57 | 43/57 / 47/57 | 46/57 / 49/57 |
| BM25-only | 24/57 / 31/57 | 32/57 / 37/57 | 37/57 / 43/57 | 39/57 / 45/57 |
| RRF(BM25+Embedding) | 34/57 / 41/57 | 40/57 / 46/57 | 44/57 / 48/57 | 46/57 / 49/57 |
| Reranked(RRF base) | 33/57 / 39/57 | 39/57 / 45/57 | 45/57 / 49/57 | 48/57 / 51/57 |
| HyDE | 31/57 / 37/57 | 36/57 / 42/57 | 39/57 / 44/57 | 40/57 / 44/57 |
| Meta-RRF(RRF+Reranked-RRF) | 36/57 / 43/57 | 40/57 / 46/57 | 45/57 / 48/57 | 48/57 / 51/57 |
| RRF(Reranked-Embedding,Reranked-BM25) | 33/57 / 39/57 | 38/57 / 44/57 | 44/57 / 49/57 | 44/57 / 49/57 |
| RRF(HyDE,BM25) | 37/57 / 42/57 | 43/57 / 49/57 | 44/57 / 50/57 | 45/57 / 50/57 |
| RRF(Embedding,BM25,HyDE,BM25-HyDE) | 37/57 / 44/57 | 43/57 / 48/57 | 45/57 / 49/57 | 46/57 / 50/57 |
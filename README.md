# PDF Text Chunking Pipeline

## Workflow

| Step | Process |
|---|---|
| 1 | PDF Input |
| 2 | Extract Text |
| 3 | Split into Overlapping Chunks |
| 4 | Generate Embeddings |
| 5 | Store in Vector Database |
| 6 | Use for Semantic Search / RAG / LLM Retrieval |

---

## Applications

- Embeddings
- Vector Databases
- RAG Pipelines
- Semantic Search
- LLM Context Retrieval

## Run

```bash
pip install -r requirements.txt
python pdf_chunking.py
```
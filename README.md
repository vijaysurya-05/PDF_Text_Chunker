          ┌───────────────┐
          │      PDF      │
          └───────┬───────┘
                  │
                  ▼
          ┌───────────────┐
          │ Extract Text  │
          └───────┬───────┘
                  │
                  ▼
     ┌─────────────────────────┐
     │ Split into Overlapping  │
     │        Chunks           │
     └──────────┬──────────────┘
                │
                ▼
      ┌──────────────────────┐
      │     Applications     │
      └──────────┬───────────┘
                 │
     ┌───────────┼───────────┐
     ▼           ▼           ▼
 Embeddings   Vector DBs    RAG

     ┌───────────┼───────────┐
     ▼                       ▼
Semantic Search     LLM Context Retrieval

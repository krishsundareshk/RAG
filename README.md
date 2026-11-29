# RAG from Scratch

A RAG pipeline over technical books, built without frameworks (no LangChain/LangGraph).

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
ollama pull nomic-embed-text
```

## Pipeline
1. `scripts/01_parse.py`  - PDFs in `data/raw/` -> `data/parsed/`
2. `scripts/02_chunk.py`  - parsed output -> `data/chunks/<strategy>.jsonl`
3. `scripts/03_index.py`  - chunks -> embeddings in `data/indexes/<strategy>__<model>/`
4. `scripts/04_eval.py`   - recall@k / MRR on `eval/questions.jsonl`

## Chunk schema (one JSON object per line)
`chunk_id, text, source, page, char_start, char_end, section_path, strategy`

## Git workflow
- `main`: always working
- `feat/*`: short-lived feature branches
- `exp/*`: experiments (may never merge)
- tags mark milestones (e.g. `v0-baseline`)

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

RAG Q&A pipeline over course slide PDFs. Users ask quiz questions; the system retrieves relevant slide content and generates grounded answers via the Claude API.

## Stack

- **Python**
- **pypdf** — PDF text extraction
- **ChromaDB** — local vector store
- **Anthropic SDK** — embeddings + answer generation (claude-sonnet-4-6)
- **python-dotenv** — environment config

## Project Structure

```
course_slides/      # source PDFs (knowledge base)
data/               # generated artifacts
  slides.json       # extracted slide content (output of ingest.py)
src/
  ingest.py         # PDF → slides.json extraction
  embed.py          # chunk + embed slides into ChromaDB
  retrieval.py      # query ChromaDB, return top-k chunks
  pipeline.py       # orchestrates retrieval + Claude answer generation
tests/
main.py             # CLI entry point
```

## Pipeline Steps (build order)

1. `src/ingest.py` — extract PDFs → `data/slides.json`
2. `src/embed.py` — embed slides → ChromaDB collection
3. `src/retrieval.py` — semantic search over collection
4. `src/pipeline.py` — full Q&A: retrieve + generate answer
5. `main.py` — CLI interface

## Environment

Copy `.env.example` to `.env` and set `ANTHROPIC_API_KEY`.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Step 1: Extract slides
python src/ingest.py

# Run Q&A (once all steps are built)
python main.py
```

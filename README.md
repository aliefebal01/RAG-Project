# RAG Q&A — Course Slides

A retrieval-augmented generation (RAG) pipeline that answers questions grounded in course slide PDFs. Ask a question; the system finds the most relevant slides and generates an answer using the Claude API — with a confidence score and source citations.

## How it works

1. **Ingest** — extracts text from PDFs into `data/slides.json`
2. **Embed** — chunks slide text and stores embeddings in a local ChromaDB vector store
3. **Retrieve** — semantic search returns the top-k most relevant slide chunks
4. **Generate** — a Claude-powered teaching assistant answers strictly from the retrieved slides, returning a structured response with confidence score and sources

## Stack

- [Anthropic Claude](https://docs.anthropic.com/) (`claude-sonnet-4-6`) — answer generation via pydantic-ai
- [ChromaDB](https://www.trychroma.com/) — local vector store
- [SentenceTransformers](https://www.sbert.net/) (`all-MiniLM-L6-v2`) — slide embeddings
- [pypdf](https://pypdf.readthedocs.io/) — PDF text extraction
- [pydantic-ai](https://ai.pydantic.dev/) — structured LLM output

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your API key
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY

# 3. Add your course slide PDFs
# Place your PDF files in the course_slides/ directory

# 4. Extract slides from PDFs
python src/ingest.py

# 5. Embed slides into ChromaDB
python src/embed.py
```

> **Note:** The `course_slides/` directory is intentionally empty in this repo. Add your own PDF files there before running the pipeline.

## Usage

```bash
python main.py
```

```
RAG Q&A — Course Slides
Type your question and press Enter. Type 'exit' to quit.

Question: What is gradient descent?

======================================================================
Q: What is gradient descent?
======================================================================

A: Gradient descent is an optimization algorithm used to minimize a loss
function by iteratively adjusting model parameters in the direction of
the negative gradient...

Confidence: [████████░░] 80% (HIGH)
Reason    : Slides explicitly cover gradient descent in the optimization lecture.

Sources:
  • 05.pdf — Slide 12: Optimization Algorithms
  • 05.pdf — Slide 14: Learning Rate Tuning
======================================================================
```

## Project structure

```
course_slides/      # source PDFs (knowledge base)
data/
  slides.json       # extracted slide content (output of ingest.py)
  chroma/           # ChromaDB vector store (generated, not tracked)
src/
  ingest.py         # PDF → slides.json
  embed.py          # chunk + embed slides into ChromaDB
  retrieval.py      # semantic search over ChromaDB collection
  pipeline.py       # retrieval + Claude answer generation
main.py             # CLI entry point
```

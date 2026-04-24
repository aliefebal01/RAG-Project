from pydantic import BaseModel, Field
from pydantic_ai import Agent
from dotenv import load_dotenv

from src.retrieval import retrieve

load_dotenv()


class Source(BaseModel):
    filename: str
    slide_number: int
    slide_title: str


class QAResponse(BaseModel):
    answer: str
    confidence: float = Field(ge=0.0, le=1.0)
    confidence_reason: str
    sources: list[Source]


SYSTEM_PROMPT = """\
You are a teaching assistant. Answer questions strictly based on the slide content provided.

Rules:
- Only use information present in the slides — do not add outside knowledge.
- Set confidence (0.0–1.0) based on how directly the slides support your answer:
    1.0 = slides explicitly cover the topic
    0.5 = slides are loosely related
    0.0 = slides do not support the answer
- In confidence_reason, briefly explain what the slides do or don't cover.
- In sources, list only the slides you actually drew from.
"""

agent = Agent(
    "claude-sonnet-4-6",
    output_type=QAResponse,
    system_prompt=SYSTEM_PROMPT,
)


def ask(question: str, top_k: int = 5) -> QAResponse:
    slides = retrieve(question, top_k=top_k)

    context = "\n\n".join(
        f"[{s['filename']} | Slide {s['slide_number']} | {s['slide_title'] or 'No title'}]\n{s['slide_text']}"
        for s in slides
    )

    prompt = f"SLIDES:\n{context}\n\nQUESTION: {question}"
    return agent.run_sync(prompt).output

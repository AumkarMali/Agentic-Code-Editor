from __future__ import annotations
from pathlib import Path
from .llm import LLM


PROMPT = Path(__file__).with_suffix("").parent / "prompts" / "planner.txt"


def plan(spec_path: Path) -> str:
    llm = LLM()
    spec = Path(spec_path).read_text()
    prompt = PROMPT.read_text() + "\n\nSPEC:\n" + spec
    return llm.complete(prompt)

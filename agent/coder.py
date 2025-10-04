from __future__ import annotations
from pathlib import Path
from typing import Optional
from .llm import LLM


PROMPT = Path(__file__).with_suffix("").parent / "prompts" / "coder.txt"


def propose_code(spec_path: Path, solution_path: Path, failing_trace: Optional[str]) -> str:
    llm = LLM()
    spec = Path(spec_path).read_text()
    base = PROMPT.read_text()

    user = f"SPEC:\n{spec}\n\n"
    if failing_trace:
        user += f"FAILING TRACE:\n{failing_trace}\n\n"

    return llm.complete(user, system=base)

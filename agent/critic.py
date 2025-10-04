from __future__ import annotations
from pathlib import Path
from .llm import LLM


PROMPT = Path(__file__).with_suffix("").parent / "prompts" / "critic.txt"


def revise(spec_path: Path, solution_code: str, failing_trace: str) -> str:
    llm = LLM()
    spec = Path(spec_path).read_text()
    system = PROMPT.read_text()

    user = (
        f"SPEC:\n{spec}\n\n"
        f"CURRENT solution.py:\n{solution_code}\n\n"
        f"PYTEST TRACE:\n{failing_trace}\n"
    )

    return llm.complete(user, system=system)

from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Attempt:
    code: str
    passed: bool
    trace: str


@dataclass
class AgentState:
    task_name: str
    spec_path: str
    solution_path: str
    tests_dir: str
    attempts: List[Attempt] = field(default_factory=list)
    max_attempts: int = 3

    @property
    def last_attempt(self) -> Optional[Attempt]:
        return self.attempts[-1] if self.attempts else None

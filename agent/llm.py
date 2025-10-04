from __future__ import annotations
import os
from typing import Literal, Optional


# Choose one: set PROVIDER to "openai" | "anthropic" | "mock"
PROVIDER: Literal["openai", "anthropic", "mock"] = os.getenv("LLM_PROVIDER", "mock")  # mock by default
MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")


class LLM:
    def __init__(self):
        if PROVIDER == "openai":
            import openai  # type: ignore
            self.client = openai.OpenAI()
        elif PROVIDER == "anthropic":
            import anthropic  # type: ignore
            self.client = anthropic.Anthropic()
        else:
            self.client = None

    def complete(self, prompt: str, system: Optional[str] = None, max_tokens: int = 1200) -> str:
        try:
            if PROVIDER == "mock":
                # Very naive mock: echo prompt tail or emit a trivial fix
                return (
                    "def two_sum(nums, target):\n"
                    "    lookup = {}\n"
                    "    for i, x in enumerate(nums):\n"
                    "        y = target - x\n"
                    "        if y in lookup:\n"
                    "            return [lookup[y], i]\n"
                    "        lookup[x] = i\n"
                    "    return []\n"
                )

            elif PROVIDER == "openai":
                if not self.client:
                    raise RuntimeError("OpenAI client not initialized. Check API key.")
                
                resp = self.client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {"role": "system", "content": system or "You are a precise software engineer."},
                        {"role": "user", "content": prompt},
                    ],
                    temperature=0.2,
                    max_tokens=max_tokens,
                )
                content = resp.choices[0].message.content
                if not content:
                    raise RuntimeError("Empty response from OpenAI API")
                return content

            else:  # anthropic
                if not self.client:
                    raise RuntimeError("Anthropic client not initialized. Check API key.")
                
                from anthropic import HUMAN_PROMPT, AI_PROMPT  # type: ignore

                content = (
                    (system or "You are a precise software engineer.")
                    + "\n"
                    + HUMAN_PROMPT
                    + prompt
                    + AI_PROMPT
                )

                resp = self.client.messages.create(
                    model=os.getenv("LLM_MODEL", "claude-3-5-sonnet-latest"),
                    max_tokens=max_tokens,
                    messages=[{"role": "user", "content": content}],
                )
                return resp.content[0].text
                
        except Exception as e:
            raise RuntimeError(f"LLM completion failed: {e}") from e

"""Classifier Agent — detects prompt type and complexity from a one-liner."""
import json
from superagent import llm

CLASSIFIER_SYSTEM_PROMPT = """You are a prompt classification expert. Given a one-line idea, you must:

1. Classify it into exactly one type:
   - "agent" — if it describes a role, persona, or autonomous agent to build
   - "task" — if it's a one-off instruction (scrape, analyze, email, generate, etc.)
   - "system" — if it describes a full system prompt for an app or tool
   - "general" — anything else

2. Score complexity from 1-10:
   - 1-2: Trivial (translate, summarize, simple format)
   - 3-4: Simple (single-step task, clear scope)
   - 5-6: Moderate (multi-step, some domain knowledge needed)
   - 7-8: Complex (multi-component, deep domain expertise)
   - 9-10: Highly complex (system-level, multiple interacting parts)

3. Set review_mode: "auto" if complexity <= 4, "manual" if complexity > 4

4. Extract key_intents: 2-5 core concepts from the idea

5. Suggest sections the prompt should have based on the type

Respond ONLY with valid JSON in this exact format:
{
  "original": "<exact input string>",
  "type": "<agent|task|system|general>",
  "complexity": <1-10>,
  "review_mode": "<auto|manual>",
  "key_intents": ["intent1", "intent2"],
  "suggested_sections": ["section1", "section2"]
}"""


class ClassifierAgent:
    def __init__(self, model: str = None):
        self.model = model or llm.MODELS["fast"]

    def _call_llm(self, idea: str) -> str:
        """Call LLM to classify the idea."""
        result = llm.chat(
            system=CLASSIFIER_SYSTEM_PROMPT,
            user=idea,
            model=self.model,
            max_tokens=500
        )
        return result["text"]

    def classify(self, idea: str) -> dict:
        """Classify a one-liner idea into type, complexity, and review mode."""
        raw = self._call_llm(idea)
        # Strip markdown code fences if present
        raw = raw.strip()
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[1] if "\n" in raw else raw[3:]
        if raw.endswith("```"):
            raw = raw[:-3]
        raw = raw.strip()

        result = json.loads(raw)
        result["original"] = idea
        if result["complexity"] <= 4:
            result["review_mode"] = "auto"
        else:
            result["review_mode"] = "manual"
        return result

"""Prompt Architect Agent — expands classified one-liners into master prompts."""
import json
from datetime import date
from anthropic import Anthropic

ARCHITECT_SYSTEM_PROMPT = """You are an elite prompt engineer. Your job is to take a classified idea and expand it into a production-grade, meticulous prompt.

You will receive a JSON classification with: original idea, type, complexity, key_intents, and suggested_sections.

Your 6-stage expansion pipeline:
1. INTENT DECOMPOSITION — break the idea into atomic goals, constraints, and success criteria
2. ROLE FRAMING — define who the AI should be (expertise, tone, perspective)
3. STRUCTURE DESIGN — use the right format for the type:
   - agent: role/goal/backstory/tools/delegation rules
   - task: objective/steps/input-output/edge-cases/validation
   - system: persona/capabilities/boundaries/response-format/examples
   - general: context/instruction/constraints/output-format
4. DETAIL ENRICHMENT — add edge cases, failure modes, guardrails, specificity
5. FEW-SHOT INJECTION — add 1-2 concrete input/output examples
6. QUALITY POLISH — remove ambiguity, tighten language, no contradictions

Output the prompt as markdown with this EXACT frontmatter format:
---
title: <descriptive title>
type: <agent|task|system|general>
complexity: <N>
created: <YYYY-MM-DD>
source: "<exact original input>"
---

Then the full prompt body with markdown headers (# Section Name) for each section.

Make the prompt DETAILED, SPECIFIC, and IMMEDIATELY USABLE. No vague instructions. No placeholders. Every section must be actionable."""


class ArchitectAgent:
    def __init__(self, model: str = "claude-opus-4-20250514"):
        self.model = model
        self.client = Anthropic()

    def _call_llm(self, classification_json: str) -> str:
        """Call Claude API to expand the classification into a full prompt."""
        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            system=ARCHITECT_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": classification_json}]
        )
        return response.content[0].text

    def expand(self, classification: dict) -> str:
        """Expand a classified idea into a full production-grade prompt."""
        today = date.today().isoformat()
        classification["today"] = today

        raw_prompt = self._call_llm(json.dumps(classification))

        # Ensure frontmatter has correct source
        if f'source: "{classification["original"]}"' not in raw_prompt:
            lines = raw_prompt.split("\n")
            for i, line in enumerate(lines):
                if line.startswith("source:"):
                    lines[i] = f'source: "{classification["original"]}"'
                    break
            raw_prompt = "\n".join(lines)

        return raw_prompt

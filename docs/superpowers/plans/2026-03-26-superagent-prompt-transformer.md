# SuperAgent Prompt Transformer — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a 3-agent crewAI pipeline that transforms single-line ideas into production-grade prompts, saves them to a library, and executes them via Claude API.

**Architecture:** Three sequential crewAI agents (Classifier → Prompt Architect → Deploy) coordinated by a pipeline runner. CLI entry point at `superagent.py` in project root. Prompts saved as markdown files with JSON index. Execution via `anthropic` SDK streaming.

**Tech Stack:** Python 3.10, crewAI 0.35.0, anthropic SDK 0.34.2, python-dotenv

---

## File Structure

```
G:/Development/agent-system/
├── superagent.py                          # CLI entry point (NEW)
├── superagent/                            # Package directory (NEW)
│   ├── __init__.py
│   ├── classifier.py                      # Classifier Agent
│   ├── architect.py                       # Prompt Architect Agent
│   ├── deployer.py                        # Deploy Agent
│   └── pipeline.py                        # Pipeline orchestrator
├── prompts/                               # Prompt library (NEW)
│   ├── agent/
│   ├── task/
│   ├── system/
│   ├── general/
│   ├── logs/
│   └── index.json
└── tests/                                 # Tests (NEW)
    └── superagent/
        ├── __init__.py
        ├── test_classifier.py
        ├── test_architect.py
        ├── test_deployer.py
        └── test_pipeline.py
```

---

### Task 1: Project Scaffolding

**Files:**
- Create: `G:/Development/agent-system/superagent/__init__.py`
- Create: `G:/Development/agent-system/tests/__init__.py`
- Create: `G:/Development/agent-system/tests/superagent/__init__.py`
- Create: `G:/Development/agent-system/prompts/index.json`
- Create: `G:/Development/agent-system/prompts/agent/.gitkeep`
- Create: `G:/Development/agent-system/prompts/task/.gitkeep`
- Create: `G:/Development/agent-system/prompts/system/.gitkeep`
- Create: `G:/Development/agent-system/prompts/general/.gitkeep`
- Create: `G:/Development/agent-system/prompts/logs/.gitkeep`

- [ ] **Step 1: Create superagent package directory and init**

```python
# G:/Development/agent-system/superagent/__init__.py
"""SuperAgent: One-liner to master prompt transformer."""
```

- [ ] **Step 2: Create test directories**

```python
# G:/Development/agent-system/tests/__init__.py
# (empty)

# G:/Development/agent-system/tests/superagent/__init__.py
# (empty)
```

- [ ] **Step 3: Create prompts library directories and empty index**

```json
// G:/Development/agent-system/prompts/index.json
[]
```

Create `.gitkeep` files in `prompts/agent/`, `prompts/task/`, `prompts/system/`, `prompts/general/`, `prompts/logs/`.

- [ ] **Step 4: Verify structure**

Run: `find G:/Development/agent-system/superagent -type f && find G:/Development/agent-system/tests -type f && find G:/Development/agent-system/prompts -type f`

Expected: All files listed above.

- [ ] **Step 5: Commit**

```bash
cd G:/Development/agent-system
git add superagent/ tests/ prompts/
git commit -m "feat: scaffold superagent package, tests, and prompts library"
```

---

### Task 2: Classifier Agent

**Files:**
- Create: `G:/Development/agent-system/superagent/classifier.py`
- Create: `G:/Development/agent-system/tests/superagent/test_classifier.py`

- [ ] **Step 1: Write the failing tests**

```python
# G:/Development/agent-system/tests/superagent/test_classifier.py
"""Tests for Classifier Agent."""
import json
import pytest
from unittest.mock import patch, MagicMock
from superagent.classifier import ClassifierAgent


class TestClassifierAgent:
    def setup_method(self):
        self.classifier = ClassifierAgent()

    def test_classify_returns_valid_json_structure(self):
        """Classifier output has all required fields."""
        with patch.object(self.classifier, '_call_llm') as mock_llm:
            mock_llm.return_value = json.dumps({
                "original": "build a chatbot",
                "type": "agent",
                "complexity": 3,
                "review_mode": "auto",
                "key_intents": ["chatbot", "conversational AI"],
                "suggested_sections": ["role", "goal", "constraints"]
            })
            result = self.classifier.classify("build a chatbot")

        assert "original" in result
        assert "type" in result
        assert "complexity" in result
        assert "review_mode" in result
        assert "key_intents" in result
        assert "suggested_sections" in result

    def test_classify_type_is_valid(self):
        """Type must be one of agent/task/system/general."""
        with patch.object(self.classifier, '_call_llm') as mock_llm:
            mock_llm.return_value = json.dumps({
                "original": "scrape websites",
                "type": "task",
                "complexity": 2,
                "review_mode": "auto",
                "key_intents": ["scraping"],
                "suggested_sections": ["objective", "steps"]
            })
            result = self.classifier.classify("scrape websites")

        assert result["type"] in ("agent", "task", "system", "general")

    def test_complexity_determines_review_mode_auto(self):
        """Complexity <= 4 should set review_mode to auto."""
        with patch.object(self.classifier, '_call_llm') as mock_llm:
            mock_llm.return_value = json.dumps({
                "original": "translate to Hindi",
                "type": "general",
                "complexity": 2,
                "review_mode": "auto",
                "key_intents": ["translation"],
                "suggested_sections": ["instruction", "output_format"]
            })
            result = self.classifier.classify("translate to Hindi")

        assert result["complexity"] <= 4
        assert result["review_mode"] == "auto"

    def test_complexity_determines_review_mode_manual(self):
        """Complexity > 4 should set review_mode to manual."""
        with patch.object(self.classifier, '_call_llm') as mock_llm:
            mock_llm.return_value = json.dumps({
                "original": "build a multi-tenant SaaS billing system",
                "type": "system",
                "complexity": 9,
                "review_mode": "manual",
                "key_intents": ["billing", "multi-tenant", "SaaS"],
                "suggested_sections": ["persona", "capabilities", "boundaries", "examples"]
            })
            result = self.classifier.classify("build a multi-tenant SaaS billing system")

        assert result["complexity"] > 4
        assert result["review_mode"] == "manual"

    def test_original_field_matches_input(self):
        """Original field must match the input string."""
        with patch.object(self.classifier, '_call_llm') as mock_llm:
            mock_llm.return_value = json.dumps({
                "original": "hello world",
                "type": "general",
                "complexity": 1,
                "review_mode": "auto",
                "key_intents": ["greeting"],
                "suggested_sections": ["instruction"]
            })
            result = self.classifier.classify("hello world")

        assert result["original"] == "hello world"
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/test_classifier.py -v`

Expected: FAIL with `ModuleNotFoundError: No module named 'superagent.classifier'`

- [ ] **Step 3: Implement the Classifier Agent**

```python
# G:/Development/agent-system/superagent/classifier.py
"""Classifier Agent — detects prompt type and complexity from a one-liner."""
import json
import os
from anthropic import Anthropic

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
    def __init__(self, model: str = "claude-sonnet-4-20250514"):
        self.model = model
        self.client = Anthropic()

    def _call_llm(self, idea: str) -> str:
        """Call Claude API to classify the idea."""
        response = self.client.messages.create(
            model=self.model,
            max_tokens=500,
            system=CLASSIFIER_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": idea}]
        )
        return response.content[0].text

    def classify(self, idea: str) -> dict:
        """Classify a one-liner idea into type, complexity, and review mode."""
        raw = self._call_llm(idea)
        result = json.loads(raw)

        # Enforce review_mode logic
        result["original"] = idea
        if result["complexity"] <= 4:
            result["review_mode"] = "auto"
        else:
            result["review_mode"] = "manual"

        return result
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/test_classifier.py -v`

Expected: All 5 tests PASS.

- [ ] **Step 5: Commit**

```bash
cd G:/Development/agent-system
git add superagent/classifier.py tests/superagent/test_classifier.py
git commit -m "feat: add Classifier Agent with type detection and complexity scoring"
```

---

### Task 3: Prompt Architect Agent

**Files:**
- Create: `G:/Development/agent-system/superagent/architect.py`
- Create: `G:/Development/agent-system/tests/superagent/test_architect.py`

- [ ] **Step 1: Write the failing tests**

```python
# G:/Development/agent-system/tests/superagent/test_architect.py
"""Tests for Prompt Architect Agent."""
import pytest
from unittest.mock import patch, MagicMock
from superagent.architect import ArchitectAgent


class TestArchitectAgent:
    def setup_method(self):
        self.architect = ArchitectAgent()

    def test_expand_returns_string_with_metadata_header(self):
        """Expanded prompt must start with YAML frontmatter."""
        classification = {
            "original": "build a code reviewer",
            "type": "agent",
            "complexity": 5,
            "review_mode": "manual",
            "key_intents": ["code review", "quality"],
            "suggested_sections": ["role", "goal", "constraints"]
        }
        fake_prompt = """---
title: Code Reviewer Agent
type: agent
complexity: 5
created: 2026-03-26
source: "build a code reviewer"
---

# Role
You are a senior code reviewer...

# Goal
Review code for quality and correctness...

# Constraints
- Focus on readability and maintainability
"""
        with patch.object(self.architect, '_call_llm', return_value=fake_prompt):
            result = self.architect.expand(classification)

        assert result.startswith("---")
        assert "title:" in result
        assert "type: agent" in result

    def test_expand_contains_role_section_for_agent_type(self):
        """Agent-type prompts must have a Role section."""
        classification = {
            "original": "build a data analyst",
            "type": "agent",
            "complexity": 4,
            "review_mode": "auto",
            "key_intents": ["data analysis"],
            "suggested_sections": ["role", "goal"]
        }
        fake_prompt = """---
title: Data Analyst Agent
type: agent
complexity: 4
created: 2026-03-26
source: "build a data analyst"
---

# Role
You are a data analyst...

# Goal
Analyze data sets...
"""
        with patch.object(self.architect, '_call_llm', return_value=fake_prompt):
            result = self.architect.expand(classification)

        assert "# Role" in result

    def test_expand_contains_objective_for_task_type(self):
        """Task-type prompts must have an Objective section."""
        classification = {
            "original": "scrape top 10 AI startups",
            "type": "task",
            "complexity": 3,
            "review_mode": "auto",
            "key_intents": ["scraping", "AI startups"],
            "suggested_sections": ["objective", "steps", "output_format"]
        }
        fake_prompt = """---
title: Scrape Top 10 AI Startups
type: task
complexity: 3
created: 2026-03-26
source: "scrape top 10 AI startups"
---

# Objective
Scrape and compile a list of top 10 AI startups...

# Steps
1. Search for AI startup rankings...

# Output Format
Return as a markdown table...
"""
        with patch.object(self.architect, '_call_llm', return_value=fake_prompt):
            result = self.architect.expand(classification)

        assert "# Objective" in result

    def test_expand_preserves_source_in_metadata(self):
        """Source field in frontmatter must match original input."""
        classification = {
            "original": "hello world bot",
            "type": "general",
            "complexity": 1,
            "review_mode": "auto",
            "key_intents": ["greeting"],
            "suggested_sections": ["instruction"]
        }
        fake_prompt = """---
title: Hello World Bot
type: general
complexity: 1
created: 2026-03-26
source: "hello world bot"
---

# Instruction
Create a simple greeting bot...
"""
        with patch.object(self.architect, '_call_llm', return_value=fake_prompt):
            result = self.architect.expand(classification)

        assert 'source: "hello world bot"' in result
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/test_architect.py -v`

Expected: FAIL with `ModuleNotFoundError: No module named 'superagent.architect'`

- [ ] **Step 3: Implement the Prompt Architect Agent**

```python
# G:/Development/agent-system/superagent/architect.py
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
            # Fix source field if LLM altered it
            lines = raw_prompt.split("\n")
            for i, line in enumerate(lines):
                if line.startswith("source:"):
                    lines[i] = f'source: "{classification["original"]}"'
                    break
            raw_prompt = "\n".join(lines)

        return raw_prompt
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/test_architect.py -v`

Expected: All 4 tests PASS.

- [ ] **Step 5: Commit**

```bash
cd G:/Development/agent-system
git add superagent/architect.py tests/superagent/test_architect.py
git commit -m "feat: add Prompt Architect Agent with 6-stage expansion pipeline"
```

---

### Task 4: Deploy Agent

**Files:**
- Create: `G:/Development/agent-system/superagent/deployer.py`
- Create: `G:/Development/agent-system/tests/superagent/test_deployer.py`

- [ ] **Step 1: Write the failing tests**

```python
# G:/Development/agent-system/tests/superagent/test_deployer.py
"""Tests for Deploy Agent."""
import json
import os
import tempfile
import pytest
from unittest.mock import patch, MagicMock
from superagent.deployer import DeployAgent


SAMPLE_PROMPT = """---
title: Test Prompt
type: task
complexity: 2
created: 2026-03-26
source: "test idea"
---

# Objective
Do a test thing.

# Steps
1. Step one.
"""

SAMPLE_CLASSIFICATION = {
    "original": "test idea",
    "type": "task",
    "complexity": 2,
    "review_mode": "auto",
    "key_intents": ["testing"],
    "suggested_sections": ["objective", "steps"]
}


class TestDeployAgent:
    def setup_method(self):
        self.temp_dir = tempfile.mkdtemp()
        self.deployer = DeployAgent(prompts_dir=self.temp_dir)

    def test_slugify(self):
        """Titles are slugified correctly."""
        assert self.deployer._slugify("Cold Email Agent for SaaS") == "cold-email-agent-for-saas"
        assert self.deployer._slugify("Hello World!!! Bot") == "hello-world-bot"

    def test_save_creates_file_in_correct_type_dir(self):
        """Prompt is saved under the correct type subdirectory."""
        self.deployer.save(SAMPLE_PROMPT, SAMPLE_CLASSIFICATION)

        expected_path = os.path.join(self.temp_dir, "task", "test-prompt.md")
        assert os.path.exists(expected_path)

        with open(expected_path, "r") as f:
            content = f.read()
        assert "# Objective" in content

    def test_save_updates_index_json(self):
        """Saving a prompt adds an entry to index.json."""
        self.deployer.save(SAMPLE_PROMPT, SAMPLE_CLASSIFICATION)

        index_path = os.path.join(self.temp_dir, "index.json")
        with open(index_path, "r") as f:
            index = json.load(f)

        assert len(index) == 1
        assert index[0]["title"] == "Test Prompt"
        assert index[0]["type"] == "task"
        assert index[0]["slug"] == "test-prompt"

    def test_save_no_duplicates_in_index(self):
        """Saving same prompt twice updates rather than duplicates index entry."""
        self.deployer.save(SAMPLE_PROMPT, SAMPLE_CLASSIFICATION)
        self.deployer.save(SAMPLE_PROMPT, SAMPLE_CLASSIFICATION)

        index_path = os.path.join(self.temp_dir, "index.json")
        with open(index_path, "r") as f:
            index = json.load(f)

        assert len(index) == 1

    def test_list_prompts_returns_saved_entries(self):
        """list_prompts returns all entries from index.json."""
        self.deployer.save(SAMPLE_PROMPT, SAMPLE_CLASSIFICATION)
        entries = self.deployer.list_prompts()

        assert len(entries) == 1
        assert entries[0]["slug"] == "test-prompt"

    def test_execute_calls_api_and_returns_result(self):
        """Execute sends prompt to Claude API and returns response."""
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text="Execution result here")]
        mock_response.usage.input_tokens = 100
        mock_response.usage.output_tokens = 200

        with patch.object(self.deployer.client, 'messages') as mock_messages:
            mock_messages.create.return_value = mock_response
            result = self.deployer.execute(SAMPLE_PROMPT)

        assert result["response"] == "Execution result here"
        assert result["tokens_in"] == 100
        assert result["tokens_out"] == 200

    def test_log_creates_log_file(self):
        """Execution log is saved to logs directory."""
        log_data = {
            "slug": "test-prompt",
            "response": "result",
            "tokens_in": 100,
            "tokens_out": 200,
            "latency": 1.5
        }
        self.deployer._save_log(log_data)

        log_files = os.listdir(os.path.join(self.temp_dir, "logs"))
        assert len(log_files) == 1
        assert log_files[0].startswith("test-prompt-")
        assert log_files[0].endswith(".json")
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/test_deployer.py -v`

Expected: FAIL with `ModuleNotFoundError: No module named 'superagent.deployer'`

- [ ] **Step 3: Implement the Deploy Agent**

```python
# G:/Development/agent-system/superagent/deployer.py
"""Deploy Agent — saves prompts to library, handles review, executes via Claude API."""
import json
import os
import re
import time
from datetime import datetime
from anthropic import Anthropic


class DeployAgent:
    def __init__(self, prompts_dir: str = None, model: str = "claude-opus-4-20250514"):
        if prompts_dir is None:
            prompts_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "prompts")
        self.prompts_dir = prompts_dir
        self.model = model
        self.client = Anthropic()
        self._ensure_dirs()

    def _ensure_dirs(self):
        """Create prompts directory structure if it doesn't exist."""
        for subdir in ["agent", "task", "system", "general", "logs"]:
            os.makedirs(os.path.join(self.prompts_dir, subdir), exist_ok=True)
        index_path = os.path.join(self.prompts_dir, "index.json")
        if not os.path.exists(index_path):
            with open(index_path, "w") as f:
                json.dump([], f)

    def _slugify(self, title: str) -> str:
        """Convert title to URL-friendly slug."""
        slug = title.lower().strip()
        slug = re.sub(r'[^a-z0-9\s-]', '', slug)
        slug = re.sub(r'[\s]+', '-', slug)
        slug = re.sub(r'-+', '-', slug)
        return slug.strip('-')

    def _extract_title(self, prompt: str) -> str:
        """Extract title from frontmatter."""
        match = re.search(r'^title:\s*(.+)$', prompt, re.MULTILINE)
        return match.group(1).strip() if match else "untitled"

    def save(self, prompt: str, classification: dict) -> str:
        """Save prompt to library and update index. Returns the file path."""
        title = self._extract_title(prompt)
        slug = self._slugify(title)
        prompt_type = classification["type"]

        # Save the prompt file
        type_dir = os.path.join(self.prompts_dir, prompt_type)
        os.makedirs(type_dir, exist_ok=True)
        file_path = os.path.join(type_dir, f"{slug}.md")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(prompt)

        # Update index
        index_path = os.path.join(self.prompts_dir, "index.json")
        with open(index_path, "r") as f:
            index = json.load(f)

        # Remove existing entry with same slug (update, not duplicate)
        index = [entry for entry in index if entry.get("slug") != slug]

        index.append({
            "title": title,
            "slug": slug,
            "type": prompt_type,
            "complexity": classification["complexity"],
            "source": classification["original"],
            "path": f"{prompt_type}/{slug}.md",
            "created": datetime.now().isoformat()
        })

        with open(index_path, "w") as f:
            json.dump(index, f, indent=2)

        return file_path

    def list_prompts(self, prompt_type: str = None) -> list:
        """List all saved prompts, optionally filtered by type."""
        index_path = os.path.join(self.prompts_dir, "index.json")
        with open(index_path, "r") as f:
            index = json.load(f)

        if prompt_type:
            index = [e for e in index if e["type"] == prompt_type]

        return index

    def load_prompt(self, slug: str) -> str:
        """Load a saved prompt by slug."""
        index = self.list_prompts()
        for entry in index:
            if entry["slug"] == slug:
                path = os.path.join(self.prompts_dir, entry["path"])
                with open(path, "r", encoding="utf-8") as f:
                    return f.read()
        raise FileNotFoundError(f"No prompt found with slug: {slug}")

    def execute(self, prompt: str) -> dict:
        """Execute a prompt via Claude API. Returns response + metrics."""
        start = time.time()

        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            messages=[{"role": "user", "content": prompt}]
        )

        latency = round(time.time() - start, 2)

        return {
            "response": response.content[0].text,
            "tokens_in": response.usage.input_tokens,
            "tokens_out": response.usage.output_tokens,
            "latency": latency
        }

    def _save_log(self, log_data: dict):
        """Save execution log to logs directory."""
        logs_dir = os.path.join(self.prompts_dir, "logs")
        os.makedirs(logs_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        slug = log_data.get("slug", "unknown")
        log_path = os.path.join(logs_dir, f"{slug}-{timestamp}.json")
        with open(log_path, "w") as f:
            json.dump(log_data, f, indent=2)
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/test_deployer.py -v`

Expected: All 7 tests PASS.

- [ ] **Step 5: Commit**

```bash
cd G:/Development/agent-system
git add superagent/deployer.py tests/superagent/test_deployer.py
git commit -m "feat: add Deploy Agent with save, execute, and logging"
```

---

### Task 5: Pipeline Orchestrator

**Files:**
- Create: `G:/Development/agent-system/superagent/pipeline.py`
- Create: `G:/Development/agent-system/tests/superagent/test_pipeline.py`

- [ ] **Step 1: Write the failing tests**

```python
# G:/Development/agent-system/tests/superagent/test_pipeline.py
"""Tests for SuperAgent Pipeline."""
import json
import tempfile
import pytest
from unittest.mock import patch, MagicMock, call
from superagent.pipeline import SuperAgentPipeline


MOCK_CLASSIFICATION = {
    "original": "build a chatbot",
    "type": "agent",
    "complexity": 3,
    "review_mode": "auto",
    "key_intents": ["chatbot"],
    "suggested_sections": ["role", "goal"]
}

MOCK_PROMPT = """---
title: Chatbot Agent
type: agent
complexity: 3
created: 2026-03-26
source: "build a chatbot"
---

# Role
You are a chatbot...

# Goal
Help users with questions...
"""

MOCK_EXECUTION = {
    "response": "Hello! I'm a chatbot.",
    "tokens_in": 50,
    "tokens_out": 100,
    "latency": 1.2
}


class TestPipeline:
    def setup_method(self):
        self.temp_dir = tempfile.mkdtemp()
        self.pipeline = SuperAgentPipeline(prompts_dir=self.temp_dir)

    def test_run_auto_mode_skips_review(self):
        """Auto mode (complexity <= 4) runs without pausing for review."""
        with patch.object(self.pipeline.classifier, 'classify', return_value=MOCK_CLASSIFICATION), \
             patch.object(self.pipeline.architect, 'expand', return_value=MOCK_PROMPT), \
             patch.object(self.pipeline.deployer, 'execute', return_value=MOCK_EXECUTION), \
             patch.object(self.pipeline.deployer, '_save_log'):

            result = self.pipeline.run("build a chatbot")

        assert result["review_mode"] == "auto"
        assert result["response"] == "Hello! I'm a chatbot."
        assert result["saved"] is True

    def test_run_manual_mode_with_approve(self):
        """Manual mode (complexity > 4) pauses for review, approve continues."""
        manual_classification = {**MOCK_CLASSIFICATION, "complexity": 7, "review_mode": "manual"}

        with patch.object(self.pipeline.classifier, 'classify', return_value=manual_classification), \
             patch.object(self.pipeline.architect, 'expand', return_value=MOCK_PROMPT), \
             patch.object(self.pipeline.deployer, 'execute', return_value=MOCK_EXECUTION), \
             patch.object(self.pipeline.deployer, '_save_log'), \
             patch('builtins.input', return_value='approve'):

            result = self.pipeline.run("build a SaaS platform")

        assert result["review_mode"] == "manual"
        assert result["user_action"] == "approve"
        assert result["saved"] is True

    def test_run_manual_mode_with_reject(self):
        """Manual mode with reject discards the prompt."""
        manual_classification = {**MOCK_CLASSIFICATION, "complexity": 7, "review_mode": "manual"}

        with patch.object(self.pipeline.classifier, 'classify', return_value=manual_classification), \
             patch.object(self.pipeline.architect, 'expand', return_value=MOCK_PROMPT), \
             patch('builtins.input', return_value='reject'):

            result = self.pipeline.run("build a SaaS platform")

        assert result["user_action"] == "reject"
        assert result["saved"] is False

    def test_run_force_review_overrides_auto(self):
        """--force-review makes even simple prompts go through manual review."""
        with patch.object(self.pipeline.classifier, 'classify', return_value=MOCK_CLASSIFICATION), \
             patch.object(self.pipeline.architect, 'expand', return_value=MOCK_PROMPT), \
             patch.object(self.pipeline.deployer, 'execute', return_value=MOCK_EXECUTION), \
             patch.object(self.pipeline.deployer, '_save_log'), \
             patch('builtins.input', return_value='approve'):

            result = self.pipeline.run("build a chatbot", force_review=True)

        assert result["user_action"] == "approve"

    def test_run_auto_flag_overrides_manual(self):
        """--auto flag makes complex prompts skip review."""
        manual_classification = {**MOCK_CLASSIFICATION, "complexity": 8, "review_mode": "manual"}

        with patch.object(self.pipeline.classifier, 'classify', return_value=manual_classification), \
             patch.object(self.pipeline.architect, 'expand', return_value=MOCK_PROMPT), \
             patch.object(self.pipeline.deployer, 'execute', return_value=MOCK_EXECUTION), \
             patch.object(self.pipeline.deployer, '_save_log'):

            result = self.pipeline.run("complex thing", auto=True)

        assert result["saved"] is True
        assert "user_action" not in result

    def test_run_dry_run_saves_but_no_execute(self):
        """--dry-run saves the prompt but does not execute it."""
        with patch.object(self.pipeline.classifier, 'classify', return_value=MOCK_CLASSIFICATION), \
             patch.object(self.pipeline.architect, 'expand', return_value=MOCK_PROMPT):

            result = self.pipeline.run("build a chatbot", dry_run=True)

        assert result["saved"] is True
        assert result.get("response") is None
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/test_pipeline.py -v`

Expected: FAIL with `ModuleNotFoundError: No module named 'superagent.pipeline'`

- [ ] **Step 3: Implement the Pipeline**

```python
# G:/Development/agent-system/superagent/pipeline.py
"""SuperAgent Pipeline — orchestrates Classifier → Architect → Deploy."""
import sys
from superagent.classifier import ClassifierAgent
from superagent.architect import ArchitectAgent
from superagent.deployer import DeployAgent


class SuperAgentPipeline:
    def __init__(self, prompts_dir: str = None):
        self.classifier = ClassifierAgent()
        self.architect = ArchitectAgent()
        self.deployer = DeployAgent(prompts_dir=prompts_dir)

    def run(self, idea: str, force_review: bool = False, auto: bool = False,
            dry_run: bool = False, type_override: str = None) -> dict:
        """Run the full pipeline: classify → expand → review → save → execute."""

        # Stage 1: Classify
        print(f"\n\033[36mClassifying...\033[0m", end=" ", flush=True)
        classification = self.classifier.classify(idea)
        if type_override:
            classification["type"] = type_override
        print(f"type={classification['type']}, complexity={classification['complexity']}/10, "
              f"mode={'MANUAL REVIEW' if classification['review_mode'] == 'manual' else 'AUTO'}")

        # Stage 2: Expand
        print(f"\n\033[36mArchitecting prompt...\033[0m\n", flush=True)
        prompt = self.architect.expand(classification)

        # Determine review mode
        needs_review = classification["review_mode"] == "manual"
        if force_review:
            needs_review = True
        if auto:
            needs_review = False

        result = {
            "classification": classification,
            "review_mode": classification["review_mode"],
            "saved": False,
            "prompt": prompt
        }

        # Stage 3: Review (if needed)
        if needs_review and not dry_run:
            print("=" * 50)
            print(f"GENERATED PROMPT ({classification['type']} | complexity: {classification['complexity']})")
            print("=" * 50)
            print(prompt)
            print("=" * 50)

            user_input = input("\n[approve / edit / reject] > ").strip().lower()
            result["user_action"] = user_input

            if user_input == "reject":
                print("\033[31mRejected.\033[0m Prompt discarded.")
                return result

            if user_input == "edit":
                print("Edit the prompt above and paste the updated version.")
                print("Type 'END' on a new line when done:")
                lines = []
                while True:
                    line = input()
                    if line.strip() == "END":
                        break
                    lines.append(line)
                prompt = "\n".join(lines)
                result["prompt"] = prompt
                result["user_action"] = "edit"
        elif not needs_review and not dry_run:
            # Auto mode: show summary
            slug = self.deployer._slugify(self.deployer._extract_title(prompt))
            print(f"\033[32mAuto-deploying:\033[0m {slug}")

        # Stage 4: Save (always, unless rejected)
        file_path = self.deployer.save(prompt, classification)
        result["saved"] = True
        result["file_path"] = file_path
        slug = self.deployer._slugify(self.deployer._extract_title(prompt))
        print(f"\n\033[32mSaved\033[0m → {file_path}")

        # Stage 5: Execute (unless dry-run)
        if not dry_run:
            print(f"\n\033[36mExecuting via Claude API...\033[0m\n")
            execution = self.deployer.execute(prompt)
            result.update(execution)

            print("=" * 50)
            print(execution["response"])
            print("=" * 50)
            print(f"\n\033[33mTokens:\033[0m {execution['tokens_in']} in / {execution['tokens_out']} out "
                  f"| \033[33mLatency:\033[0m {execution['latency']}s")

            # Save log
            log_data = {"slug": slug, **execution}
            self.deployer._save_log(log_data)
            print(f"\033[32mLog saved.\033[0m")
        else:
            print(f"\n\033[33mDry run\033[0m — prompt saved but not executed.")

        return result
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/test_pipeline.py -v`

Expected: All 6 tests PASS.

- [ ] **Step 5: Commit**

```bash
cd G:/Development/agent-system
git add superagent/pipeline.py tests/superagent/test_pipeline.py
git commit -m "feat: add SuperAgent pipeline orchestrator with tiered review"
```

---

### Task 6: CLI Entry Point

**Files:**
- Create: `G:/Development/agent-system/superagent.py`

- [ ] **Step 1: Write the CLI entry point**

```python
# G:/Development/agent-system/superagent.py
"""SuperAgent CLI — transform one-liners into master prompts."""
import argparse
import json
import sys
from superagent.pipeline import SuperAgentPipeline
from superagent.deployer import DeployAgent


def main():
    parser = argparse.ArgumentParser(
        description="SuperAgent: Transform one-line ideas into production-grade prompts",
        usage="python superagent.py \"your idea here\" [options]"
    )
    parser.add_argument("idea", nargs="?", help="One-line idea to transform")
    parser.add_argument("--force-review", action="store_true", help="Always pause for review")
    parser.add_argument("--auto", action="store_true", help="Skip review, auto-deploy")
    parser.add_argument("--dry-run", action="store_true", help="Save but don't execute")
    parser.add_argument("--type", choices=["agent", "task", "system", "general"],
                        help="Override detected prompt type")
    parser.add_argument("--list", action="store_true", help="List all saved prompts")
    parser.add_argument("--run", metavar="SLUG", help="Re-execute a saved prompt by slug")
    parser.add_argument("--browse", action="store_true", help="Browse prompts by type")

    args = parser.parse_args()

    # --list: show all saved prompts
    if args.list:
        deployer = DeployAgent()
        prompts = deployer.list_prompts()
        if not prompts:
            print("No saved prompts yet.")
            return
        print(f"\n{'Slug':<40} {'Type':<10} {'Complexity':<12} {'Source'}")
        print("-" * 90)
        for p in prompts:
            print(f"{p['slug']:<40} {p['type']:<10} {p['complexity']:<12} {p['source']}")
        print(f"\nTotal: {len(prompts)} prompts")
        return

    # --browse: browse by type
    if args.browse:
        deployer = DeployAgent()
        for ptype in ["agent", "task", "system", "general"]:
            prompts = deployer.list_prompts(prompt_type=ptype)
            if prompts:
                print(f"\n\033[36m[{ptype.upper()}]\033[0m ({len(prompts)})")
                for p in prompts:
                    print(f"  {p['slug']} — {p['source']}")
        return

    # --run: re-execute a saved prompt
    if args.run:
        deployer = DeployAgent()
        try:
            prompt = deployer.load_prompt(args.run)
        except FileNotFoundError:
            print(f"Error: No prompt found with slug '{args.run}'")
            sys.exit(1)
        print(f"\n\033[36mRe-executing:\033[0m {args.run}\n")
        result = deployer.execute(prompt)
        print("=" * 50)
        print(result["response"])
        print("=" * 50)
        print(f"\n\033[33mTokens:\033[0m {result['tokens_in']} in / {result['tokens_out']} out "
              f"| \033[33mLatency:\033[0m {result['latency']}s")
        deployer._save_log({"slug": args.run, **result})
        return

    # Main flow: transform an idea
    if not args.idea:
        parser.print_help()
        sys.exit(1)

    pipeline = SuperAgentPipeline()
    pipeline.run(
        idea=args.idea,
        force_review=args.force_review,
        auto=args.auto,
        dry_run=args.dry_run,
        type_override=args.type
    )


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Verify CLI help works**

Run: `cd G:/Development/agent-system && python superagent.py --help`

Expected:
```
usage: python superagent.py "your idea here" [options]

SuperAgent: Transform one-line ideas into production-grade prompts

positional arguments:
  idea                  One-line idea to transform

options:
  --force-review        Always pause for review
  --auto                Skip review, auto-deploy
  --dry-run             Save but don't execute
  --type {agent,task,system,general}
                        Override detected prompt type
  --list                List all saved prompts
  --run SLUG            Re-execute a saved prompt by slug
  --browse              Browse prompts by type
```

- [ ] **Step 3: Commit**

```bash
cd G:/Development/agent-system
git add superagent.py
git commit -m "feat: add SuperAgent CLI entry point with all flags"
```

---

### Task 7: Run All Tests & Integration Smoke Test

**Files:**
- No new files

- [ ] **Step 1: Run the full test suite**

Run: `cd G:/Development/agent-system && python -m pytest tests/superagent/ -v`

Expected: All 22 tests PASS.

- [ ] **Step 2: Integration smoke test (dry-run)**

Run: `cd G:/Development/agent-system && python superagent.py "build a resume parser agent" --dry-run`

Expected: Classifies, expands, saves to `prompts/agent/resume-parser-agent.md`, does NOT execute.

- [ ] **Step 3: Verify saved prompt**

Run: `cd G:/Development/agent-system && cat prompts/agent/resume-parser-agent.md | head -20`

Expected: Markdown with frontmatter, title, role section.

- [ ] **Step 4: Verify index updated**

Run: `cd G:/Development/agent-system && cat prompts/index.json`

Expected: JSON array with one entry for "resume-parser-agent".

- [ ] **Step 5: Test --list flag**

Run: `cd G:/Development/agent-system && python superagent.py --list`

Expected: Table showing the saved resume-parser-agent prompt.

- [ ] **Step 6: Commit**

```bash
cd G:/Development/agent-system
git add -A
git commit -m "test: verify full superagent pipeline with integration smoke test"
```

---

### Task 8: Replace Stub prompt_engineering_agent.py

**Files:**
- Modify: `G:/Development/agent-system/corporate/prompt_engineering_agent.py`

- [ ] **Step 1: Update the stub to use SuperAgent**

```python
# G:/Development/agent-system/corporate/prompt_engineering_agent.py
"""
Prompt Engineering Agent - Now powered by SuperAgent Pipeline
Specializes in crafting, testing, and optimizing prompts for maximum LLM effectiveness
"""
from superagent.pipeline import SuperAgentPipeline


class PromptEngineeringAgent:
    def __init__(self, model: str = "claude-opus-4-20250514"):
        self.model = model
        self.pipeline = SuperAgentPipeline()

    def optimize_prompt(self, idea: str, force_review: bool = False) -> dict:
        """Transform a one-liner idea into a production-grade prompt."""
        return self.pipeline.run(idea=idea, force_review=force_review)

    def create_and_save(self, idea: str) -> dict:
        """Create and save a prompt without executing it."""
        return self.pipeline.run(idea=idea, dry_run=True)

    def execute_saved(self, slug: str) -> dict:
        """Re-execute a previously saved prompt by slug."""
        prompt = self.pipeline.deployer.load_prompt(slug)
        return self.pipeline.deployer.execute(prompt)

    def list_prompts(self, prompt_type: str = None) -> list:
        """List all saved prompts."""
        return self.pipeline.deployer.list_prompts(prompt_type=prompt_type)
```

- [ ] **Step 2: Verify import works**

Run: `cd G:/Development/agent-system && python -c "from corporate.prompt_engineering_agent import PromptEngineeringAgent; print('OK')"`

Expected: `OK`

- [ ] **Step 3: Commit**

```bash
cd G:/Development/agent-system
git add corporate/prompt_engineering_agent.py
git commit -m "refactor: replace prompt_engineering_agent stub with SuperAgent pipeline"
```

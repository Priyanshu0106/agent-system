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

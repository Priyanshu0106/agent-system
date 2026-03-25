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

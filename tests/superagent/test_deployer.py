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

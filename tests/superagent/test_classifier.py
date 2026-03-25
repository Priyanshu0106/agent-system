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

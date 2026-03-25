"""
Multi-Agent System - Built with crewAI and Anthropic Claude API

5 Main Agents + 10 Sub-Agents + 3 Agent Teams
"""

from orchestrator import AgentOrchestrator

from agents.researcher_agent import ResearcherAgent
from agents.architect_agent import ArchitectAgent
from agents.implementer_agent import ImplementerAgent
from agents.reviewer_agent import ReviewerAgent
from agents.optimizer_agent import OptimizerAgent

from teams.research_team import ResearchTeam
from teams.development_team import DevelopmentTeam
from teams.quality_team import QualityTeam

__version__ = "1.0.0"
__author__ = "Priyanshu Agrawal"

__all__ = [
    "AgentOrchestrator",
    "ResearcherAgent",
    "ArchitectAgent",
    "ImplementerAgent",
    "ReviewerAgent",
    "OptimizerAgent",
    "ResearchTeam",
    "DevelopmentTeam",
    "QualityTeam",
]

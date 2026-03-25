"""
Agent Orchestrator - Coordinates all agents, sub-agents, and teams
"""
from agents.researcher_agent import ResearcherAgent
from agents.architect_agent import ArchitectAgent
from agents.implementer_agent import ImplementerAgent
from agents.reviewer_agent import ReviewerAgent
from agents.optimizer_agent import OptimizerAgent

from sub_agents.data_fetcher import DataFetcherAgent
from sub_agents.pattern_analyzer import PatternAnalyzerAgent
from sub_agents.api_designer import APIDesignerAgent
from sub_agents.schema_designer import SchemaDesignerAgent
from sub_agents.unit_test_writer import UnitTestWriterAgent
from sub_agents.integration_test_writer import IntegrationTestWriterAgent
from sub_agents.security_reviewer import SecurityReviewerAgent
from sub_agents.performance_reviewer import PerformanceReviewerAgent
from sub_agents.cache_optimizer import CacheOptimizerAgent
from sub_agents.query_optimizer import QueryOptimizerAgent

from teams.research_team import ResearchTeam
from teams.development_team import DevelopmentTeam
from teams.quality_team import QualityTeam

class AgentOrchestrator:
    """
    Master orchestrator for all agents, sub-agents, and teams

    5 Main Agents:
    - Researcher: Information gathering and analysis
    - Architect: System design
    - Implementer: Code implementation
    - Reviewer: Quality assurance
    - Optimizer: Performance optimization

    10 Sub-Agents:
    - Data Fetcher: Data retrieval
    - Pattern Analyzer: Pattern recognition
    - API Designer: API design
    - Schema Designer: Database schema design
    - Unit Test Writer: Unit test creation
    - Integration Test Writer: Integration test creation
    - Security Reviewer: Security analysis
    - Performance Reviewer: Performance analysis
    - Cache Optimizer: Caching strategy
    - Query Optimizer: Query optimization

    3 Agent Teams:
    - Research Team: Data gathering and analysis
    - Development Team: Full development pipeline
    - Quality Team: Quality assurance and optimization
    """

    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self._initialize_agents()
        self._initialize_teams()

    def _initialize_agents(self):
        """Initialize all main agents"""
        self.researcher = ResearcherAgent(self.model)
        self.architect = ArchitectAgent(self.model)
        self.implementer = ImplementerAgent(self.model)
        self.reviewer = ReviewerAgent(self.model)
        self.optimizer = OptimizerAgent(self.model)

        self.agents = {
            "researcher": self.researcher,
            "architect": self.architect,
            "implementer": self.implementer,
            "reviewer": self.reviewer,
            "optimizer": self.optimizer
        }

    def _initialize_sub_agents(self):
        """Initialize all sub-agents"""
        self.data_fetcher = DataFetcherAgent(self.model)
        self.pattern_analyzer = PatternAnalyzerAgent(self.model)
        self.api_designer = APIDesignerAgent(self.model)
        self.schema_designer = SchemaDesignerAgent(self.model)
        self.unit_test_writer = UnitTestWriterAgent(self.model)
        self.integration_test_writer = IntegrationTestWriterAgent(self.model)
        self.security_reviewer = SecurityReviewerAgent(self.model)
        self.performance_reviewer = PerformanceReviewerAgent(self.model)
        self.cache_optimizer = CacheOptimizerAgent(self.model)
        self.query_optimizer = QueryOptimizerAgent(self.model)

        self.sub_agents = {
            "data_fetcher": self.data_fetcher,
            "pattern_analyzer": self.pattern_analyzer,
            "api_designer": self.api_designer,
            "schema_designer": self.schema_designer,
            "unit_test_writer": self.unit_test_writer,
            "integration_test_writer": self.integration_test_writer,
            "security_reviewer": self.security_reviewer,
            "performance_reviewer": self.performance_reviewer,
            "cache_optimizer": self.cache_optimizer,
            "query_optimizer": self.query_optimizer
        }

    def _initialize_teams(self):
        """Initialize all agent teams"""
        self.research_team = ResearchTeam(self.model)
        self.development_team = DevelopmentTeam(self.model)
        self.quality_team = QualityTeam(self.model)

        self.teams = {
            "research": self.research_team,
            "development": self.development_team,
            "quality": self.quality_team
        }

    def get_agent(self, agent_name: str):
        """Get a specific main agent"""
        return self.agents.get(agent_name)

    def get_sub_agent(self, sub_agent_name: str):
        """Get a specific sub-agent"""
        self._initialize_sub_agents()
        return self.sub_agents.get(sub_agent_name)

    def get_team(self, team_name: str):
        """Get a specific team"""
        return self.teams.get(team_name)

    def list_agents(self) -> dict:
        """List all available agents"""
        return {
            "main_agents": list(self.agents.keys()),
            "teams": list(self.teams.keys())
        }

    def execute_research(self, topic: str) -> dict:
        """Execute research team"""
        return self.research_team.execute(topic)

    def execute_development(self, requirements: str, language: str = "python") -> dict:
        """Execute development team"""
        return self.development_team.execute(requirements, language)

    def execute_quality(self, code_content: str) -> dict:
        """Execute quality team"""
        return self.quality_team.execute(code_content)

    def status(self) -> dict:
        """Get system status"""
        return {
            "model": self.model,
            "main_agents": len(self.agents),
            "teams": len(self.teams),
            "status": "ready"
        }

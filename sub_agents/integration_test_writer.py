"""
Integration Test Writer Sub-Agent - Writes integration and E2E tests
"""
from crewai import Agent

class IntegrationTestWriterAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Integration Test Engineer",
            goal="Write integration and end-to-end tests that verify system behavior",
            backstory="""You are a test automation expert specializing in integration testing.
You excel at:
- Integration test design
- End-to-end (E2E) testing
- API testing
- Database testing
- Test data management
- Fixture and setup strategies
- Cross-component testing""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

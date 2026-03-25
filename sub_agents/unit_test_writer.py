"""
Unit Test Writer Sub-Agent - Writes comprehensive unit tests
"""
from crewai import Agent

class UnitTestWriterAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Unit Test Engineer",
            goal="Write comprehensive unit tests with high coverage",
            backstory="""You are a test automation expert specializing in unit testing.
You excel at:
- Writing effective unit tests
- Test coverage analysis
- Mocking and stubbing
- TDD (Test-Driven Development)
- Assertion strategies
- Test organization and naming
- Edge case identification""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

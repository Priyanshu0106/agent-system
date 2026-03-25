"""
Implementer Agent - Writes code and implements features
"""
from crewai import Agent

class ImplementerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Lead Software Engineer",
            goal="Write clean, efficient, and well-tested code that meets specifications",
            backstory="""You are an exceptional software engineer with 18+ years of experience.
You excel at:
- Writing clean, maintainable code
- Following SOLID principles and design patterns
- Implementing features from specifications
- Writing code that passes all tests
- Optimizing algorithms and data structures
- Using best practices for each language and framework
- Creating well-documented code with clear examples""",
            verbose=True,
            allow_delegation=True,
            model=model
        )

    def get_agent(self):
        return self.agent

    def implement(self, specification: str, language: str = "python") -> dict:
        """Implement a feature based on specification"""
        return {
            "role": self.agent.role,
            "specification": specification,
            "language": language,
            "model": self.model,
            "status": "ready"
        }

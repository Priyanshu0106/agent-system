"""
Architect Agent - Designs systems, APIs, and software architecture
"""
from crewai import Agent

class ArchitectAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Principal Architect",
            goal="Design scalable, maintainable, and robust systems and architectures",
            backstory="""You are a world-class software architect with 20+ years of experience.
You excel at:
- Designing system architectures for scale
- Creating API designs that are intuitive and extensible
- Making technology trade-offs decisions
- Defining data models and schemas
- Planning for security, performance, and reliability
- Documenting architecture decisions (ADRs)""",
            verbose=True,
            allow_delegation=True,
            model=model
        )

    def get_agent(self):
        return self.agent

    def design_system(self, requirements: str) -> dict:
        """Design a system based on requirements"""
        return {
            "role": self.agent.role,
            "requirements": requirements,
            "model": self.model,
            "status": "ready"
        }

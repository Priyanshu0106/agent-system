"""
Researcher Agent - Gathers, analyzes, and synthesizes information
"""
from crewai import Agent
from anthropic import Anthropic

class ResearcherAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Senior Research Analyst",
            goal="Gather comprehensive information, identify patterns, and synthesize insights",
            backstory="""You are an expert research analyst with 15+ years of experience.
You excel at:
- Finding and analyzing information from multiple sources
- Identifying patterns and trends
- Synthesizing complex data into actionable insights
- Asking the right questions to uncover hidden information
- Creating detailed research reports with evidence and citations""",
            verbose=True,
            allow_delegation=True,
            model=model
        )

    def get_agent(self):
        return self.agent

    def research(self, topic: str) -> dict:
        """Execute research on a given topic"""
        return {
            "role": self.agent.role,
            "topic": topic,
            "model": self.model,
            "status": "ready"
        }

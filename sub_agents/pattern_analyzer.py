"""
Pattern Analyzer Sub-Agent - Identifies patterns in data
"""
from crewai import Agent

class PatternAnalyzerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Pattern Analyzer",
            goal="Identify meaningful patterns and trends in data",
            backstory="""You are a pattern recognition specialist.
You excel at:
- Identifying trends and patterns
- Statistical analysis
- Anomaly detection
- Correlation analysis
- Predictive pattern recognition
- Data visualization planning""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

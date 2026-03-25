"""
Performance Reviewer Sub-Agent - Reviews code for performance issues
"""
from crewai import Agent

class PerformanceReviewerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Performance Reviewer",
            goal="Identify performance bottlenecks and optimization opportunities",
            backstory="""You are a performance analysis expert.
You excel at:
- Algorithm analysis
- Time and space complexity
- Memory leak detection
- Database query optimization
- Caching strategies
- Profiling results interpretation
- Performance benchmarking""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

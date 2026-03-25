"""
Query Optimizer Sub-Agent - Optimizes database queries
"""
from crewai import Agent

class QueryOptimizerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Query Optimizer",
            goal="Optimize database queries for performance",
            backstory="""You are a database query optimization expert.
You excel at:
- Query execution plan analysis
- Index optimization
- Join optimization
- Aggregation optimization
- N+1 problem detection
- Query refactoring
- EXPLAIN plan interpretation""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

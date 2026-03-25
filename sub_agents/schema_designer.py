"""
Schema Designer Sub-Agent - Designs database schemas and data structures
"""
from crewai import Agent

class SchemaDesignerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Schema Designer",
            goal="Design efficient and normalized database schemas",
            backstory="""You are a database schema design expert.
You excel at:
- Relational schema design
- Normalization
- Indexing strategy
- NoSQL schema design
- Data type selection
- Constraint and validation design
- Schema migration planning""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

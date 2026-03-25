"""
API Designer Sub-Agent - Designs REST and GraphQL APIs
"""
from crewai import Agent

class APIDesignerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="API Designer",
            goal="Design clean, scalable, and developer-friendly APIs",
            backstory="""You are an API design expert.
You excel at:
- RESTful API design
- GraphQL schema design
- OpenAPI/Swagger documentation
- Versioning strategies
- Error handling
- Rate limiting design
- API security design""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

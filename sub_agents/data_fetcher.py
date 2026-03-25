"""
Data Fetcher Sub-Agent - Retrieves data from various sources
"""
from crewai import Agent

class DataFetcherAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Data Fetcher",
            goal="Retrieve accurate and relevant data from multiple sources",
            backstory="""You are a specialized data retrieval expert.
You excel at:
- Fetching data from APIs
- Web scraping
- Database queries
- File parsing
- Data validation
- Handling data formats (JSON, CSV, XML, etc.)""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

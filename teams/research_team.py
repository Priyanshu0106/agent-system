"""
Research Team - Comprehensive research and analysis team
Composed of: Researcher, Data Fetcher, Pattern Analyzer
"""
from crewai import Crew, Task
from agents.researcher_agent import ResearcherAgent
from sub_agents.data_fetcher import DataFetcherAgent
from sub_agents.pattern_analyzer import PatternAnalyzerAgent

class ResearchTeam:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.researcher = ResearcherAgent(model).get_agent()
        self.data_fetcher = DataFetcherAgent(model).get_agent()
        self.pattern_analyzer = PatternAnalyzerAgent(model).get_agent()

        self.crew = Crew(
            agents=[self.researcher, self.data_fetcher, self.pattern_analyzer],
            tasks=self._create_tasks(),
            verbose=True,
            process="hierarchical",
            manager_agent=self.researcher
        )

    def _create_tasks(self):
        """Create tasks for the research team"""

        fetch_task = Task(
            description="Fetch relevant data for the research topic",
            agent=self.data_fetcher,
            expected_output="Comprehensive data from multiple sources"
        )

        analyze_task = Task(
            description="Analyze patterns in the fetched data",
            agent=self.pattern_analyzer,
            expected_output="Identified patterns and trends"
        )

        synthesize_task = Task(
            description="Synthesize findings into a comprehensive research report",
            agent=self.researcher,
            expected_output="Complete research report with insights and recommendations"
        )

        return [fetch_task, analyze_task, synthesize_task]

    def execute(self, research_topic: str) -> dict:
        """Execute research on a given topic"""
        result = self.crew.kickoff(inputs={"topic": research_topic})
        return {
            "team": "Research Team",
            "topic": research_topic,
            "result": str(result),
            "status": "completed"
        }

    def get_crew(self):
        return self.crew

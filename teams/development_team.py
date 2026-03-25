"""
Development Team - Full software development pipeline
Composed of: Architect, Implementer, Unit Test Writer, Integration Test Writer
"""
from crewai import Crew, Task
from agents.architect_agent import ArchitectAgent
from agents.implementer_agent import ImplementerAgent
from sub_agents.unit_test_writer import UnitTestWriterAgent
from sub_agents.integration_test_writer import IntegrationTestWriterAgent

class DevelopmentTeam:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.architect = ArchitectAgent(model).get_agent()
        self.implementer = ImplementerAgent(model).get_agent()
        self.unit_test_writer = UnitTestWriterAgent(model).get_agent()
        self.integration_test_writer = IntegrationTestWriterAgent(model).get_agent()

        self.crew = Crew(
            agents=[self.architect, self.implementer, self.unit_test_writer, self.integration_test_writer],
            tasks=self._create_tasks(),
            verbose=True,
            process="hierarchical",
            manager_agent=self.architect
        )

    def _create_tasks(self):
        """Create tasks for the development team"""

        design_task = Task(
            description="Design the system architecture and components",
            agent=self.architect,
            expected_output="Complete system design with architecture diagrams and component specifications"
        )

        implement_task = Task(
            description="Implement features according to the design",
            agent=self.implementer,
            expected_output="Clean, well-structured code implementation"
        )

        unit_test_task = Task(
            description="Write comprehensive unit tests",
            agent=self.unit_test_writer,
            expected_output="Unit test suite with high coverage"
        )

        integration_test_task = Task(
            description="Write integration and end-to-end tests",
            agent=self.integration_test_writer,
            expected_output="Integration test suite covering system workflows"
        )

        return [design_task, implement_task, unit_test_task, integration_test_task]

    def execute(self, requirements: str, language: str = "python") -> dict:
        """Execute the development pipeline"""
        result = self.crew.kickoff(inputs={
            "requirements": requirements,
            "language": language
        })
        return {
            "team": "Development Team",
            "requirements": requirements,
            "language": language,
            "result": str(result),
            "status": "completed"
        }

    def get_crew(self):
        return self.crew

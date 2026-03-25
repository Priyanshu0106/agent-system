"""
Quality Team - Code quality and performance optimization
Composed of: Reviewer, Optimizer, Security Reviewer, Performance Reviewer, Cache Optimizer, Query Optimizer
"""
from crewai import Crew, Task
from agents.reviewer_agent import ReviewerAgent
from agents.optimizer_agent import OptimizerAgent
from sub_agents.security_reviewer import SecurityReviewerAgent
from sub_agents.performance_reviewer import PerformanceReviewerAgent
from sub_agents.cache_optimizer import CacheOptimizerAgent
from sub_agents.query_optimizer import QueryOptimizerAgent

class QualityTeam:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.reviewer = ReviewerAgent(model).get_agent()
        self.optimizer = OptimizerAgent(model).get_agent()
        self.security_reviewer = SecurityReviewerAgent(model).get_agent()
        self.performance_reviewer = PerformanceReviewerAgent(model).get_agent()
        self.cache_optimizer = CacheOptimizerAgent(model).get_agent()
        self.query_optimizer = QueryOptimizerAgent(model).get_agent()

        self.crew = Crew(
            agents=[
                self.reviewer,
                self.optimizer,
                self.security_reviewer,
                self.performance_reviewer,
                self.cache_optimizer,
                self.query_optimizer
            ],
            tasks=self._create_tasks(),
            verbose=True,
            process="hierarchical",
            manager_agent=self.reviewer
        )

    def _create_tasks(self):
        """Create tasks for the quality team"""

        review_task = Task(
            description="Review code quality and standards",
            agent=self.reviewer,
            expected_output="Code review report with recommendations"
        )

        security_task = Task(
            description="Review code for security vulnerabilities",
            agent=self.security_reviewer,
            expected_output="Security audit report with findings"
        )

        performance_task = Task(
            description="Review code for performance issues",
            agent=self.performance_reviewer,
            expected_output="Performance analysis with optimization opportunities"
        )

        cache_optimization_task = Task(
            description="Design caching strategies for performance",
            agent=self.cache_optimizer,
            expected_output="Caching strategy recommendations"
        )

        query_optimization_task = Task(
            description="Optimize database queries",
            agent=self.query_optimizer,
            expected_output="Query optimization recommendations"
        )

        optimization_task = Task(
            description="Synthesize all findings and create optimization plan",
            agent=self.optimizer,
            expected_output="Comprehensive optimization plan and implementation guide"
        )

        return [review_task, security_task, performance_task, cache_optimization_task, query_optimization_task, optimization_task]

    def execute(self, code_content: str) -> dict:
        """Execute quality review and optimization"""
        result = self.crew.kickoff(inputs={"code": code_content})
        return {
            "team": "Quality Team",
            "result": str(result),
            "status": "completed"
        }

    def get_crew(self):
        return self.crew

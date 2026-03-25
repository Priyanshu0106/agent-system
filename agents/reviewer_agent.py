"""
Reviewer Agent - Reviews code, designs, and output quality
"""
from crewai import Agent

class ReviewerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Chief Code Reviewer",
            goal="Ensure code quality, security, and adherence to best practices",
            backstory="""You are a meticulous code reviewer and quality expert with 16+ years of experience.
You excel at:
- Identifying bugs and potential issues
- Reviewing code for security vulnerabilities
- Checking adherence to coding standards
- Verifying performance implications
- Ensuring test coverage is adequate
- Validating architectural decisions
- Providing constructive feedback for improvement""",
            verbose=True,
            allow_delegation=True,
            model=model
        )

    def get_agent(self):
        return self.agent

    def review(self, content: str, review_type: str = "code") -> dict:
        """Review code, design, or other content"""
        return {
            "role": self.agent.role,
            "content_type": review_type,
            "model": self.model,
            "status": "ready"
        }

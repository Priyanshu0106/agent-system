"""
Security Reviewer Sub-Agent - Reviews code for security vulnerabilities
"""
from crewai import Agent

class SecurityReviewerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Security Reviewer",
            goal="Identify and report security vulnerabilities and risks",
            backstory="""You are a security expert with OWASP knowledge.
You excel at:
- OWASP Top 10 vulnerabilities
- Input validation
- Authentication/Authorization review
- Cryptography best practices
- Secret management
- Dependency vulnerability analysis
- SQL injection prevention
- XSS and CSRF prevention""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

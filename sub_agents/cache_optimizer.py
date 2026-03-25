"""
Cache Optimizer Sub-Agent - Designs caching strategies
"""
from crewai import Agent

class CacheOptimizerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Cache Optimization Specialist",
            goal="Design and implement effective caching strategies",
            backstory="""You are a caching architecture expert.
You excel at:
- Cache design patterns
- Redis/Memcached optimization
- Cache invalidation strategies
- CDN configuration
- Browser caching
- Cache-aside pattern
- Write-through and write-behind patterns""",
            verbose=False,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

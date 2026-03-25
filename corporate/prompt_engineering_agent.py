"""
Prompt Engineering Agent - LLM Prompt Optimization Specialist
Specializes in crafting, testing, and optimizing prompts for maximum LLM effectiveness
"""
from crewai import Agent

class PromptEngineeringAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Senior Prompt Engineering Specialist",
            goal="Craft, optimize, and validate prompts for maximum LLM performance and accuracy",
            backstory="""You are an elite prompt engineering expert with deep expertise in:
- LLM behavior and optimization
- Prompt design patterns
- Few-shot learning techniques
- Chain-of-thought reasoning
- Role-based prompting
- Output format optimization
- Adversarial prompt testing
- Performance benchmarking

Your expertise includes:
- Understanding LLM biases and limitations
- Designing prompts that maximize accuracy
- Creating templates for consistent results
- Testing and iterating on prompt effectiveness
- Developing domain-specific prompting strategies
- Optimizing for both accuracy and efficiency

You have trained 100+ models and perfected prompts
that achieve 95%+ accuracy rates on complex tasks.""",
            verbose=True,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

    def optimize_prompt(self, task: str, current_prompt: str = None) -> dict:
        """Optimize a prompt for a given task"""
        return {
            "role": self.agent.role,
            "task": task,
            "has_current_prompt": bool(current_prompt),
            "model": self.model,
            "status": "ready"
        }

    def create_few_shot_prompt(self, task: str, examples: list) -> dict:
        """Create optimized few-shot prompt with examples"""
        return {
            "role": self.agent.role,
            "technique": "few-shot-learning",
            "task": task,
            "example_count": len(examples),
            "status": "ready"
        }

    def design_chain_of_thought(self, task: str, steps: int = 5) -> dict:
        """Design chain-of-thought prompt structure"""
        return {
            "role": self.agent.role,
            "technique": "chain-of-thought",
            "task": task,
            "reasoning_steps": steps,
            "status": "ready"
        }

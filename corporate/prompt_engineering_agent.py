"""
Prompt Engineering Agent - Now powered by SuperAgent Pipeline
Specializes in crafting, testing, and optimizing prompts for maximum LLM effectiveness
"""
from superagent.pipeline import SuperAgentPipeline


class PromptEngineeringAgent:
    def __init__(self):
        self.pipeline = SuperAgentPipeline()

    def optimize_prompt(self, idea: str, force_review: bool = False) -> dict:
        """Transform a one-liner idea into a production-grade prompt."""
        return self.pipeline.run(idea=idea, force_review=force_review)

    def create_and_save(self, idea: str) -> dict:
        """Create and save a prompt without executing it."""
        return self.pipeline.run(idea=idea, dry_run=True)

    def execute_saved(self, slug: str) -> dict:
        """Re-execute a previously saved prompt by slug."""
        prompt = self.pipeline.deployer.load_prompt(slug)
        return self.pipeline.deployer.execute(prompt)

    def list_prompts(self, prompt_type: str = None) -> list:
        """List all saved prompts."""
        return self.pipeline.deployer.list_prompts(prompt_type=prompt_type)

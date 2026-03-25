"""Deploy Agent — saves prompts to library, handles review, executes via Claude API."""
import json
import os
import re
import time
from datetime import datetime
from anthropic import Anthropic


class DeployAgent:
    def __init__(self, prompts_dir: str = None, model: str = "claude-opus-4-20250514"):
        if prompts_dir is None:
            prompts_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "prompts")
        self.prompts_dir = prompts_dir
        self.model = model
        self.client = Anthropic()
        self._ensure_dirs()

    def _ensure_dirs(self):
        """Create prompts directory structure if it doesn't exist."""
        for subdir in ["agent", "task", "system", "general", "logs"]:
            os.makedirs(os.path.join(self.prompts_dir, subdir), exist_ok=True)
        index_path = os.path.join(self.prompts_dir, "index.json")
        if not os.path.exists(index_path):
            with open(index_path, "w") as f:
                json.dump([], f)

    def _slugify(self, title: str) -> str:
        """Convert title to URL-friendly slug."""
        slug = title.lower().strip()
        slug = re.sub(r'[^a-z0-9\s-]', '', slug)
        slug = re.sub(r'[\s]+', '-', slug)
        slug = re.sub(r'-+', '-', slug)
        return slug.strip('-')

    def _extract_title(self, prompt: str) -> str:
        """Extract title from frontmatter."""
        match = re.search(r'^title:\s*(.+)$', prompt, re.MULTILINE)
        return match.group(1).strip() if match else "untitled"

    def save(self, prompt: str, classification: dict) -> str:
        """Save prompt to library and update index. Returns the file path."""
        title = self._extract_title(prompt)
        slug = self._slugify(title)
        prompt_type = classification["type"]

        type_dir = os.path.join(self.prompts_dir, prompt_type)
        os.makedirs(type_dir, exist_ok=True)
        file_path = os.path.join(type_dir, f"{slug}.md")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(prompt)

        index_path = os.path.join(self.prompts_dir, "index.json")
        with open(index_path, "r") as f:
            index = json.load(f)

        index = [entry for entry in index if entry.get("slug") != slug]

        index.append({
            "title": title,
            "slug": slug,
            "type": prompt_type,
            "complexity": classification["complexity"],
            "source": classification["original"],
            "path": f"{prompt_type}/{slug}.md",
            "created": datetime.now().isoformat()
        })

        with open(index_path, "w") as f:
            json.dump(index, f, indent=2)

        return file_path

    def list_prompts(self, prompt_type: str = None) -> list:
        """List all saved prompts, optionally filtered by type."""
        index_path = os.path.join(self.prompts_dir, "index.json")
        with open(index_path, "r") as f:
            index = json.load(f)
        if prompt_type:
            index = [e for e in index if e["type"] == prompt_type]
        return index

    def load_prompt(self, slug: str) -> str:
        """Load a saved prompt by slug."""
        index = self.list_prompts()
        for entry in index:
            if entry["slug"] == slug:
                path = os.path.join(self.prompts_dir, entry["path"])
                with open(path, "r", encoding="utf-8") as f:
                    return f.read()
        raise FileNotFoundError(f"No prompt found with slug: {slug}")

    def execute(self, prompt: str) -> dict:
        """Execute a prompt via Claude API. Returns response + metrics."""
        start = time.time()
        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            messages=[{"role": "user", "content": prompt}]
        )
        latency = round(time.time() - start, 2)
        return {
            "response": response.content[0].text,
            "tokens_in": response.usage.input_tokens,
            "tokens_out": response.usage.output_tokens,
            "latency": latency
        }

    def _save_log(self, log_data: dict):
        """Save execution log to logs directory."""
        logs_dir = os.path.join(self.prompts_dir, "logs")
        os.makedirs(logs_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        slug = log_data.get("slug", "unknown")
        log_path = os.path.join(logs_dir, f"{slug}-{timestamp}.json")
        with open(log_path, "w") as f:
            json.dump(log_data, f, indent=2)

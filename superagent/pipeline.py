"""SuperAgent Pipeline — orchestrates Classifier -> Architect -> Deploy."""
import sys
from superagent.classifier import ClassifierAgent
from superagent.architect import ArchitectAgent
from superagent.deployer import DeployAgent


class SuperAgentPipeline:
    def __init__(self, prompts_dir: str = None):
        self.classifier = ClassifierAgent()
        self.architect = ArchitectAgent()
        self.deployer = DeployAgent(prompts_dir=prompts_dir)

    def run(self, idea: str, force_review: bool = False, auto: bool = False,
            dry_run: bool = False, type_override: str = None) -> dict:
        """Run the full pipeline: classify -> expand -> review -> save -> execute."""

        # Stage 1: Classify
        print(f"\n\033[36mClassifying...\033[0m", end=" ", flush=True)
        classification = self.classifier.classify(idea)
        if type_override:
            classification["type"] = type_override
        print(f"type={classification['type']}, complexity={classification['complexity']}/10, "
              f"mode={'MANUAL REVIEW' if classification['review_mode'] == 'manual' else 'AUTO'}")

        # Stage 2: Expand
        print(f"\n\033[36mArchitecting prompt...\033[0m\n", flush=True)
        prompt = self.architect.expand(classification)

        # Determine review mode
        needs_review = classification["review_mode"] == "manual"
        if force_review:
            needs_review = True
        if auto:
            needs_review = False

        result = {
            "classification": classification,
            "review_mode": classification["review_mode"],
            "saved": False,
            "prompt": prompt
        }

        # Stage 3: Review (if needed)
        if needs_review and not dry_run:
            print("=" * 50)
            print(f"GENERATED PROMPT ({classification['type']} | complexity: {classification['complexity']})")
            print("=" * 50)
            print(prompt)
            print("=" * 50)

            user_input = input("\n[approve / edit / reject] > ").strip().lower()
            result["user_action"] = user_input

            if user_input == "reject":
                print("\033[31mRejected.\033[0m Prompt discarded.")
                return result

            if user_input == "edit":
                print("Edit the prompt above and paste the updated version.")
                print("Type 'END' on a new line when done:")
                lines = []
                while True:
                    line = input()
                    if line.strip() == "END":
                        break
                    lines.append(line)
                prompt = "\n".join(lines)
                result["prompt"] = prompt
                result["user_action"] = "edit"
        elif not needs_review and not dry_run:
            slug = self.deployer._slugify(self.deployer._extract_title(prompt))
            print(f"\033[32mAuto-deploying:\033[0m {slug}")

        # Stage 4: Save (always, unless rejected)
        file_path = self.deployer.save(prompt, classification)
        result["saved"] = True
        result["file_path"] = file_path
        slug = self.deployer._slugify(self.deployer._extract_title(prompt))
        print(f"\n\033[32mSaved\033[0m -> {file_path}")

        # Stage 5: Execute (unless dry-run)
        if not dry_run:
            print(f"\n\033[36mExecuting via Claude API...\033[0m\n")
            execution = self.deployer.execute(prompt)
            result.update(execution)

            print("=" * 50)
            print(execution["response"])
            print("=" * 50)
            print(f"\n\033[33mTokens:\033[0m {execution['tokens_in']} in / {execution['tokens_out']} out "
                  f"| \033[33mLatency:\033[0m {execution['latency']}s")

            log_data = {"slug": slug, **execution}
            self.deployer._save_log(log_data)
            print(f"\033[32mLog saved.\033[0m")
        else:
            print(f"\n\033[33mDry run\033[0m -- prompt saved but not executed.")

        return result

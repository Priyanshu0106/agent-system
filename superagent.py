# G:/Development/agent-system/superagent.py
"""SuperAgent CLI — transform one-liners into master prompts."""
import argparse
import json
import sys
from superagent.pipeline import SuperAgentPipeline
from superagent.deployer import DeployAgent


def main():
    parser = argparse.ArgumentParser(
        description="SuperAgent: Transform one-line ideas into production-grade prompts",
        usage="python superagent.py \"your idea here\" [options]"
    )
    parser.add_argument("idea", nargs="?", help="One-line idea to transform")
    parser.add_argument("--force-review", action="store_true", help="Always pause for review")
    parser.add_argument("--auto", action="store_true", help="Skip review, auto-deploy")
    parser.add_argument("--dry-run", action="store_true", help="Save but don't execute")
    parser.add_argument("--type", choices=["agent", "task", "system", "general"],
                        help="Override detected prompt type")
    parser.add_argument("--list", action="store_true", help="List all saved prompts")
    parser.add_argument("--run", metavar="SLUG", help="Re-execute a saved prompt by slug")
    parser.add_argument("--browse", action="store_true", help="Browse prompts by type")

    args = parser.parse_args()

    # --list: show all saved prompts
    if args.list:
        deployer = DeployAgent()
        prompts = deployer.list_prompts()
        if not prompts:
            print("No saved prompts yet.")
            return
        print(f"\n{'Slug':<40} {'Type':<10} {'Complexity':<12} {'Source'}")
        print("-" * 90)
        for p in prompts:
            print(f"{p['slug']:<40} {p['type']:<10} {p['complexity']:<12} {p['source']}")
        print(f"\nTotal: {len(prompts)} prompts")
        return

    # --browse: browse by type
    if args.browse:
        deployer = DeployAgent()
        for ptype in ["agent", "task", "system", "general"]:
            prompts = deployer.list_prompts(prompt_type=ptype)
            if prompts:
                print(f"\n\033[36m[{ptype.upper()}]\033[0m ({len(prompts)})")
                for p in prompts:
                    print(f"  {p['slug']} — {p['source']}")
        return

    # --run: re-execute a saved prompt
    if args.run:
        deployer = DeployAgent()
        try:
            prompt = deployer.load_prompt(args.run)
        except FileNotFoundError:
            print(f"Error: No prompt found with slug '{args.run}'")
            sys.exit(1)
        print(f"\n\033[36mRe-executing:\033[0m {args.run}\n")
        result = deployer.execute(prompt)
        print("=" * 50)
        print(result["response"])
        print("=" * 50)
        print(f"\n\033[33mTokens:\033[0m {result['tokens_in']} in / {result['tokens_out']} out "
              f"| \033[33mLatency:\033[0m {result['latency']}s")
        deployer._save_log({"slug": args.run, **result})
        return

    # Main flow: transform an idea
    if not args.idea:
        parser.print_help()
        sys.exit(1)

    pipeline = SuperAgentPipeline()
    pipeline.run(
        idea=args.idea,
        force_review=args.force_review,
        auto=args.auto,
        dry_run=args.dry_run,
        type_override=args.type
    )


if __name__ == "__main__":
    main()

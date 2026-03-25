# SuperAgent: One-Liner to Master Prompt Transformer

**Date:** 2026-03-26
**Author:** Priyanshu Agrawal
**Status:** Approved
**Location:** `G:/Development/agent-system/`

---

## Overview

A 3-agent crewAI pipeline that transforms any single-line idea into a detailed, production-grade prompt — then saves it to a library and executes it via Claude API.

**Input:** One sentence (e.g., "build a cold email agent for SaaS founders")
**Output:** Meticulous, structured master prompt — saved, reviewed, and executed.

---

## Architecture

```
User Input (one-liner)
    |
    v
+----------------------+
|  Classifier Agent    |  Detects type (agent/task/system/general)
|                      |  Scores complexity (1-10)
|                      |  Routes: <=4 auto-deploy, >4 manual review
+----------+-----------+
           |
           v
+----------------------+
|  Prompt Architect    |  6-stage expansion pipeline
|  Agent               |  Produces structured markdown prompt
+----------+-----------+
           |
           v
+----------------------+
|  Deploy Agent        |  Saves to library, handles review,
|                      |  executes via Claude API
+----------------------+
```

All agents use Claude Opus 4.6 via Anthropic SDK.

---

## Agent 1: Classifier Agent

**Role:** Intent Detector & Complexity Scorer

**Responsibilities:**
1. Takes raw one-liner input
2. Classifies into prompt type:
   - `agent` — role/backstory/goal for a crewAI agent
   - `task` — one-off instruction (scrape, analyze, email, etc.)
   - `system` — full system prompt for an app/tool
   - `general` — anything else
3. Scores complexity 1-10 based on:
   - Number of implied subtasks
   - Domain specificity
   - Ambiguity level
   - Required context depth
4. Determines review mode: `auto` (complexity <= 4) or `manual` (complexity > 4)

**Output format:**
```json
{
  "original": "build a cold email agent for SaaS founders",
  "type": "agent",
  "complexity": 7,
  "review_mode": "manual",
  "key_intents": ["email automation", "personalization", "SaaS domain"],
  "suggested_sections": ["role", "goal", "constraints", "output_format", "examples"]
}
```

---

## Agent 2: Prompt Architect Agent

**Role:** Master Prompt Engineer — core brain of the system

**6-Stage Expansion Pipeline:**

1. **Intent Decomposition** — breaks the idea into atomic goals, constraints, and success criteria
2. **Role Framing** — defines who the AI should be (expertise, tone, perspective)
3. **Structure Design** — picks the best prompt format based on type:
   - `agent` -> role/goal/backstory/tools/delegation rules
   - `task` -> objective/steps/input-output/edge-cases/validation
   - `system` -> persona/capabilities/boundaries/response-format/examples
   - `general` -> context/instruction/constraints/output-format
4. **Detail Enrichment** — adds edge cases, failure modes, guardrails, specificity where the one-liner was vague
5. **Few-Shot Injection** — adds 1-2 concrete input/output examples so the prompt is self-documenting
6. **Quality Polish** — removes ambiguity, tightens language, ensures no contradictions

**Output:** Complete production-grade prompt as structured markdown with metadata header:
```markdown
---
title: Cold Email Agent for SaaS Founders
type: agent
complexity: 7
created: 2026-03-26
source: "build a cold email agent for SaaS founders"
---

# Role
...

# Goal
...

# Constraints
...

# Output Format
...

# Examples
...
```

---

## Agent 3: Deploy Agent

**Role:** Librarian + Executor

### Save (always)
- Saves to `G:/Development/agent-system/prompts/<type>/<slug>.md`
- Folder structure: `prompts/agent/`, `prompts/task/`, `prompts/system/`, `prompts/general/`
- Filename: slugified title (e.g., `cold-email-agent-saas-founders.md`)
- Updates `prompts/index.json` — registry of all saved prompts with metadata

### Review (tiered)
- **Auto path (complexity <= 4):** One-line summary -> save -> execute -> show result
- **Manual path (complexity > 4):** Print full prompt -> wait for user input:
  - `approve` — save + execute
  - `edit` — open for inline edits, then re-run
  - `reject` — discard, optionally retry with feedback

### Execute
- Calls Claude API via `anthropic` SDK
- Sends generated prompt as system/user message depending on type
- Streams response back to terminal
- Logs execution to `prompts/logs/<slug>-<timestamp>.json`:
  - Input prompt, output response, tokens used, latency

### Directory Structure
```
prompts/
  agent/
  task/
  system/
  general/
  index.json
  logs/
```

---

## CLI Interface

**Entry point:** `G:/Development/agent-system/superagent.py`

### Usage
```bash
# Transform and deploy
python superagent.py "scrape top 10 AI startups and their funding"

# With flags
python superagent.py "build a resume parser" --force-review
python superagent.py "translate this to Hindi" --auto
python superagent.py --list
python superagent.py --run <slug>
python superagent.py --browse
python superagent.py "idea here" --type agent
python superagent.py "idea here" --dry-run
```

### Flags
| Flag | Description |
|------|-------------|
| `--force-review` | Always pause for review regardless of complexity |
| `--auto` | Always auto-deploy regardless of complexity |
| `--list` | List all saved prompts from the library |
| `--run <slug>` | Re-execute a previously saved prompt |
| `--browse` | Browse prompts interactively by type |
| `--type <type>` | Override classifier's type detection |
| `--dry-run` | Generate and save prompt but don't execute |

### Terminal Flow
```
$ python superagent.py "build a cold email agent for SaaS founders"

Classifying... type=agent, complexity=7/10, mode=MANUAL REVIEW

Architecting prompt...

--------------------------------------
GENERATED PROMPT (agent | complexity: 7)
--------------------------------------
# Role
You are an elite cold outreach specialist...
...

[approve / edit / reject] > approve

Saved -> prompts/agent/cold-email-agent-saas-founders.md
Executing via Claude API...
--------------------------------------
<response streams here>
--------------------------------------
Tokens: 1,240 in / 3,890 out | Latency: 4.2s
Log -> prompts/logs/cold-email-agent-saas-founders-20260326-1430.json
```

---

## Tech Stack

- **Framework:** crewAI (already installed)
- **LLM:** Claude Opus 4.6 via `anthropic` SDK (already installed)
- **Language:** Python 3
- **Storage:** Markdown files + JSON index
- **No new dependencies required**

---

## Integration with Existing System

- Lives inside `G:/Development/agent-system/` alongside existing agents
- Reuses the `anthropic` SDK setup already in the project
- Prompt library at `agent-system/prompts/` is accessible to all other agents
- The existing `prompt_engineering_agent.py` (currently a stub) will be replaced by the Prompt Architect Agent

---

## Success Criteria

1. Single command transforms any one-liner into a detailed prompt
2. Classification correctly identifies prompt type and complexity 90%+ of the time
3. Generated prompts are immediately usable — no manual editing needed for simple prompts
4. Tiered review works: simple prompts auto-deploy, complex ones pause
5. All prompts are saved, indexed, and re-executable
6. Execution logs capture tokens, latency, and full I/O

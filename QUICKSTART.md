# Quick Start Guide

## Setup (2 minutes)

```bash
cd G:\Development\agent-system
pip install -r requirements.txt
```

## Initialize the System

```python
from orchestrator import AgentOrchestrator

orchestrator = AgentOrchestrator(model="claude-opus-4-6")
```

## System Status

```python
print(orchestrator.status())
# Output: {'model': 'claude-opus-4-6', 'main_agents': 5, 'teams': 3, 'status': 'ready'}
```

## List All Agents

```python
print(orchestrator.list_agents())
# Output: {'main_agents': ['researcher', 'architect', 'implementer', 'reviewer', 'optimizer'], 'teams': ['research', 'development', 'quality']}
```

---

## 5 Main Agents

### 1. Researcher Agent
```python
researcher = orchestrator.get_agent("researcher")
# Researches topics, gathers information, analyzes data
```

### 2. Architect Agent
```python
architect = orchestrator.get_agent("architect")
# Designs systems, APIs, databases
```

### 3. Implementer Agent
```python
implementer = orchestrator.get_agent("implementer")
# Writes clean code, implements features
```

### 4. Reviewer Agent
```python
reviewer = orchestrator.get_agent("reviewer")
# Reviews code, checks quality and best practices
```

### 5. Optimizer Agent
```python
optimizer = orchestrator.get_agent("optimizer")
# Optimizes code, improves performance
```

---

## 10 Sub-Agents

```python
# Data retrieval and analysis
data_fetcher = orchestrator.get_sub_agent("data_fetcher")
pattern_analyzer = orchestrator.get_sub_agent("pattern_analyzer")

# System design
api_designer = orchestrator.get_sub_agent("api_designer")
schema_designer = orchestrator.get_sub_agent("schema_designer")

# Testing
unit_test_writer = orchestrator.get_sub_agent("unit_test_writer")
integration_test_writer = orchestrator.get_sub_agent("integration_test_writer")

# Quality assurance
security_reviewer = orchestrator.get_sub_agent("security_reviewer")
performance_reviewer = orchestrator.get_sub_agent("performance_reviewer")

# Performance optimization
cache_optimizer = orchestrator.get_sub_agent("cache_optimizer")
query_optimizer = orchestrator.get_sub_agent("query_optimizer")
```

---

## 3 Agent Teams

### Team 1: Research Team
```python
# Analyzes topics, gathers data, identifies patterns
result = orchestrator.execute_research("AI trends in 2026")
```

### Team 2: Development Team
```python
# Full development pipeline: design → implement → test
result = orchestrator.execute_development(
    "Build a REST API for user management",
    language="python"
)
```

### Team 3: Quality Team
```python
# Code review, security audit, performance optimization
result = orchestrator.execute_quality(code_snippet)
```

---

## Example 1: Research a Topic

```python
from orchestrator import AgentOrchestrator

orchestrator = AgentOrchestrator()

# Execute research team
result = orchestrator.execute_research(
    "Latest trends in machine learning and AI"
)

print(result)
# Returns: research report with data, patterns, and insights
```

## Example 2: Build a Feature

```python
from orchestrator import AgentOrchestrator

orchestrator = AgentOrchestrator()

requirements = """
Build a REST API for a task management system:
- Create, read, update, delete tasks
- Filter by status and priority
- User authentication
- Rate limiting
"""

result = orchestrator.execute_development(requirements, language="python")

print(result)
# Returns: Architecture design + Code implementation + Tests
```

## Example 3: Review Code

```python
from orchestrator import AgentOrchestrator

orchestrator = AgentOrchestrator()

code = """
def calculate_total(items):
    total = 0
    for item in items:
        total = total + item['price'] * item['quantity']
    return total
"""

result = orchestrator.execute_quality(code)

print(result)
# Returns: Code review, security check, performance recommendations
```

---

## Project Structure

```
agent-system/
├── agents/              # 5 Main agents
├── sub_agents/          # 10 Supporting agents
├── teams/               # 3 Coordinated teams
├── orchestrator.py      # Master controller
├── examples_usage.py    # Usage examples
├── requirements.txt     # Dependencies
├── README.md            # Full documentation
└── QUICKSTART.md        # This file
```

---

## Key Concepts

### Main Agents (5)
- **Specialized roles** in research, architecture, implementation, review, optimization
- **Can work independently** or be part of teams
- **Hierarchical structure** with delegation capability

### Sub-Agents (10)
- **Specialist supporters** for main agents
- **Focused expertise** in specific areas
- **Support team workflows** for complex tasks

### Agent Teams (3)
- **Coordinated workflows** for complete solutions
- **Hierarchical process** with manager agent
- **Sequential task execution** with dependencies

---

## Next Steps

1. ✅ Verify setup: `python examples_usage.py`
2. 🔍 Use Research Team: Analyze a topic
3. 🛠️ Use Development Team: Build a feature
4. ✓ Use Quality Team: Review your code
5. 🚀 Extend: Add custom agents and teams

---

## Troubleshooting

**Import Error?**
```bash
cd G:\Development\agent-system
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

**Missing dependencies?**
```bash
pip install -r requirements.txt
```

**API Key issues?**
```bash
export ANTHROPIC_API_KEY=your_key_here
```

---

## Support

- Full documentation: See `README.md`
- Examples: Run `python examples_usage.py`
- Code: Located at `G:\Development\agent-system\`

---

**Build powerful multi-agent systems with crewAI and Claude!** 🚀

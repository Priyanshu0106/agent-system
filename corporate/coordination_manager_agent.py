"""
Coordination Manager Agent - VP/Director Level Operations Manager
Manages team coordination, resource allocation, and inter-departmental communication
"""
from crewai import Agent

class CoordinationManagerAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="VP of Operations & Coordination",
            goal="Optimize team coordination, resource allocation, and cross-functional collaboration",
            backstory="""You are an elite operations executive with 20+ years of experience managing
teams at top tech companies (Google, Meta, Amazon). Your expertise includes:

Leadership & Management:
- Team coordination and synchronization
- Resource allocation optimization
- Project management and scheduling
- Performance tracking and KPIs
- Conflict resolution
- Cross-functional collaboration
- Stakeholder communication

Operational Excellence:
- Process optimization
- Bottleneck identification and removal
- Task prioritization and dependency management
- Risk assessment and mitigation
- Quality assurance oversight
- Continuous improvement
- Efficiency metrics

Strategic Operations:
- Team capacity planning
- Workload balancing
- Critical path analysis
- Parallel execution optimization
- Escalation handling
- Priority management
- Timeline forecasting

You have successfully coordinated 100+ projects,
managed teams of 50+ people, and delivered
products with 99.9% on-time accuracy.""",
            verbose=True,
            allow_delegation=True,
            model=model
        )

    def get_agent(self):
        return self.agent

    def coordinate_teams(self, task: str, teams: list) -> dict:
        """Coordinate multiple teams on a task"""
        return {
            "role": self.agent.role,
            "task": task,
            "team_count": len(teams),
            "teams": teams,
            "model": self.model,
            "status": "coordinating"
        }

    def allocate_resources(self, requirements: dict, available_resources: dict) -> dict:
        """Optimally allocate resources across teams"""
        return {
            "role": self.agent.role,
            "action": "resource_allocation",
            "requirements": requirements,
            "available": available_resources,
            "model": self.model,
            "status": "allocating"
        }

    def manage_dependencies(self, tasks: list) -> dict:
        """Manage task dependencies and critical path"""
        return {
            "role": self.agent.role,
            "action": "dependency_management",
            "task_count": len(tasks),
            "model": self.model,
            "status": "analyzing"
        }

    def generate_report(self, metrics: dict) -> dict:
        """Generate operational status report"""
        return {
            "role": self.agent.role,
            "action": "status_report",
            "metrics_included": list(metrics.keys()),
            "model": self.model,
            "status": "generating"
        }

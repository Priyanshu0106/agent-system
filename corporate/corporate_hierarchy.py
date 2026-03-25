"""
Corporate Hierarchy - FAANG-Style Organizational Structure
Implements a real company structure with proper chain of command and delegation
"""
from typing import Dict, List

class CorporateHierarchy:
    """
    Organizational structure inspired by Google/Meta/Amazon/Apple/Microsoft

    Structure:
    CEO (Executive)
        ├── Coordination Manager (VP/Director)
        │   ├── Research Department Head (SVP)
        │   ├── Development Department Head (SVP)
        │   └── Quality Department Head (SVP)
        │
        ├── Prompt Engineering Division (VP)
        │   └── Prompt Engineering Agent
        │
        └── Data Division (VP)
            └── Web Scraper Agent
    """

    def __init__(self):
        self.hierarchy = {
            "executive_level": {
                "ceo": {
                    "title": "Chief Executive Officer",
                    "level": 0,
                    "authority": "ultimate",
                    "reports_to": None,
                    "manages": [
                        "coordination_manager",
                        "prompt_engineering_vp",
                        "data_vp"
                    ]
                }
            },
            "director_level": {
                "coordination_manager": {
                    "title": "VP of Operations & Coordination",
                    "level": 1,
                    "authority": "high",
                    "reports_to": "ceo",
                    "manages": [
                        "research_department_head",
                        "development_department_head",
                        "quality_department_head"
                    ]
                },
                "prompt_engineering_vp": {
                    "title": "VP of Prompt Engineering",
                    "level": 1,
                    "authority": "high",
                    "reports_to": "ceo",
                    "manages": ["prompt_engineering_agent"]
                },
                "data_vp": {
                    "title": "VP of Data & Web Intelligence",
                    "level": 1,
                    "authority": "high",
                    "reports_to": "ceo",
                    "manages": ["web_scraper_agent"]
                }
            },
            "department_level": {
                "research_department_head": {
                    "title": "SVP - Research Division",
                    "level": 2,
                    "authority": "medium-high",
                    "reports_to": "coordination_manager",
                    "manages": ["researcher_agent", "data_fetcher", "pattern_analyzer"]
                },
                "development_department_head": {
                    "title": "SVP - Engineering Division",
                    "level": 2,
                    "authority": "medium-high",
                    "reports_to": "coordination_manager",
                    "manages": [
                        "architect_agent",
                        "implementer_agent",
                        "unit_test_writer",
                        "integration_test_writer"
                    ]
                },
                "quality_department_head": {
                    "title": "SVP - Quality & Excellence Division",
                    "level": 2,
                    "authority": "medium-high",
                    "reports_to": "coordination_manager",
                    "manages": [
                        "reviewer_agent",
                        "security_reviewer",
                        "performance_reviewer",
                        "optimizer_agent"
                    ]
                }
            },
            "team_level": {
                "research_team": {
                    "title": "Research Team",
                    "level": 3,
                    "reports_to": "research_department_head",
                    "members": ["researcher_agent", "data_fetcher", "pattern_analyzer"]
                },
                "development_team": {
                    "title": "Development Team",
                    "level": 3,
                    "reports_to": "development_department_head",
                    "members": [
                        "architect_agent",
                        "implementer_agent",
                        "unit_test_writer",
                        "integration_test_writer"
                    ]
                },
                "quality_team": {
                    "title": "Quality Team",
                    "level": 3,
                    "reports_to": "quality_department_head",
                    "members": [
                        "reviewer_agent",
                        "security_reviewer",
                        "performance_reviewer",
                        "optimizer_agent"
                    ]
                }
            }
        }

    def get_organizational_chart(self) -> str:
        """Return ASCII organizational chart"""
        return """
        ╔════════════════════════════════════════════════════════════════════════╗
        ║                    CORPORATE HIERARCHY (FAANG-Style)                   ║
        ╚════════════════════════════════════════════════════════════════════════╝

                                    ┌─── CEO ───┐
                                    │ Executive │
                                    └─────┬─────┘
                    ┌───────────────────┼───────────────────┐
                    │                   │                   │
            ┌───────▼────────┐ ┌─────────▼──────┐ ┌────────▼──────────┐
            │ Coordination   │ │ Prompt Eng VP  │ │  Data & Web VP    │
            │ Manager (VP)   │ │  (VP level)    │ │   (VP level)      │
            └───────┬────────┘ └────────┬───────┘ └────────┬──────────┘
                    │                  │                  │
        ┌───────────┼────────────┐    │                  │
        │           │            │    │                  │
    ┌───▼────┐  ┌──▼────┐  ┌───▼──┐  │          ┌─────────▼─────────┐
    │Research│  │Develop│  │Quality│  │          │  Web Scraper    │
    │Head    │  │Head   │  │Head   │  │          │  Agent          │
    │(SVP)   │  │(SVP)  │  │(SVP)  │  │          │  (Specialist)   │
    └───┬────┘  └──┬────┘  └───┬──┘  │          └─────────────────┘
        │          │            │    │
    ┌───┴──────────┴────────────┴───┐│      ┌──────────────────────┐
    │                               ││      │ Prompt Engineering   │
    │  TEAM MEMBERS                ││      │ Agent                │
    │                               ││      │ (Specialist)         │
    │ Research Team:               ││      └──────────────────────┘
    │ • Researcher Agent           ││
    │ • Data Fetcher               ││
    │ • Pattern Analyzer           ││
    │                               ││
    │ Development Team:             ││
    │ • Architect Agent            ││
    │ • Implementer Agent          ││
    │ • Unit Test Writer           ││
    │ • Integration Test Writer    ││
    │                               ││
    │ Quality Team:                 ││
    │ • Reviewer Agent             ││
    │ • Security Reviewer          ││
    │ • Performance Reviewer       ││
    │ • Optimizer Agent            ││
    │ • Cache Optimizer            ││
    │ • Query Optimizer            ││
    │                               ││
    └───────────────────────────────┘│
                                     │
                    ┌────────────────┘
                    │
            ┌───────▼─────────┐
            │ API Designer    │
            │ Schema Designer │
            └─────────────────┘
        """

    def get_reporting_structure(self) -> Dict:
        """Get reporting structure for audits"""
        return self.hierarchy

    def get_department(self, department_name: str) -> Dict:
        """Get specific department details"""
        for level in self.hierarchy.values():
            for dept_id, dept_info in level.items():
                if dept_id == department_name:
                    return dept_info
        return None

    def get_reports_for(self, position: str) -> List[str]:
        """Get direct reports for a position"""
        for level in self.hierarchy.values():
            for pos_id, pos_info in level.items():
                if pos_id == position:
                    return pos_info.get("manages", [])
        return []

    def is_authorized(self, position: str, action_type: str) -> bool:
        """Check if position is authorized for action"""
        authority_levels = {
            "ultimate": ["strategic_decision", "final_approval", "budget_approval", "hiring", "firing"],
            "high": ["team_coordination", "resource_allocation", "project_approval", "hiring"],
            "medium-high": ["team_management", "task_assignment", "performance_review"],
            "medium": ["task_execution", "quality_assurance"],
            "low": ["task_execution"]
        }

        for level in self.hierarchy.values():
            for pos_id, pos_info in level.items():
                if pos_id == position:
                    auth_level = pos_info.get("authority", "low")
                    allowed_actions = authority_levels.get(auth_level, [])
                    return action_type in allowed_actions

        return False

    def get_chain_of_command(self, position: str) -> List[str]:
        """Get chain of command from position to CEO"""
        chain = [position]
        current = position

        for level in self.hierarchy.values():
            for pos_id, pos_info in level.items():
                if pos_id == current:
                    reports_to = pos_info.get("reports_to")
                    if reports_to:
                        chain.append(reports_to)
                        current = reports_to
                    break

        return chain

    def get_hierarchy_level(self, position: str) -> int:
        """Get hierarchy level (0 = CEO, higher = lower)"""
        for level in self.hierarchy.values():
            for pos_id, pos_info in level.items():
                if pos_id == position:
                    return pos_info.get("level", 99)
        return 99

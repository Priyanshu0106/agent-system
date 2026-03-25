"""
Example Usage - Demonstrating Agent System Capabilities
"""

import os
from orchestrator import AgentOrchestrator

def example_1_basic_status():
    """Example 1: Check system status"""
    print("\n=== Example 1: System Status ===")
    orchestrator = AgentOrchestrator(model="claude-opus-4-6")
    status = orchestrator.status()
    print(f"System Status: {status}")
    return orchestrator


def example_2_list_agents(orchestrator):
    """Example 2: List all available agents and teams"""
    print("\n=== Example 2: Available Agents and Teams ===")
    agents_info = orchestrator.list_agents()
    print(f"Main Agents: {agents_info['main_agents']}")
    print(f"Teams: {agents_info['teams']}")
    return agents_info


def example_3_research_team(orchestrator):
    """Example 3: Execute Research Team"""
    print("\n=== Example 3: Research Team Execution ===")
    topic = "Latest trends in AI and Machine Learning"
    print(f"Researching: {topic}")

    # This would execute in production
    # result = orchestrator.execute_research(topic)
    # print(f"Research Result: {result}")

    print("Research team would analyze data and provide insights")
    return True


def example_4_development_team(orchestrator):
    """Example 4: Execute Development Team"""
    print("\n=== Example 4: Development Team Execution ===")
    requirements = """
    Build a REST API for a user management system with:
    - User registration and authentication
    - User profile management
    - Role-based access control
    """
    print(f"Requirements: {requirements}")

    # This would execute in production
    # result = orchestrator.execute_development(requirements, language="python")
    # print(f"Development Result: {result}")

    print("Development team would design, implement, and test the API")
    return True


def example_5_quality_team(orchestrator):
    """Example 5: Execute Quality Team"""
    print("\n=== Example 5: Quality Team Execution ===")
    code = """
    def process_user_data(users):
        results = []
        for user in users:
            if user['active']:
                results.append(user['email'].lower())
        return results
    """
    print(f"Code to review: {code}")

    # This would execute in production
    # result = orchestrator.execute_quality(code)
    # print(f"Quality Result: {result}")

    print("Quality team would review security, performance, and provide optimizations")
    return True


def example_6_individual_agents(orchestrator):
    """Example 6: Access individual agents"""
    print("\n=== Example 6: Individual Agent Access ===")

    researcher = orchestrator.get_agent("researcher")
    print(f"Researcher Agent Role: {researcher.role if researcher else 'Not found'}")

    architect = orchestrator.get_agent("architect")
    print(f"Architect Agent Role: {architect.role if architect else 'Not found'}")

    return True


def example_7_sub_agents(orchestrator):
    """Example 7: Access sub-agents"""
    print("\n=== Example 7: Sub-Agent Access ===")

    data_fetcher = orchestrator.get_sub_agent("data_fetcher")
    print(f"Data Fetcher Role: {data_fetcher.role if data_fetcher else 'Not found'}")

    security_reviewer = orchestrator.get_sub_agent("security_reviewer")
    print(f"Security Reviewer Role: {security_reviewer.role if security_reviewer else 'Not found'}")

    return True


def example_8_workflow_scenario(orchestrator):
    """Example 8: Complex workflow scenario"""
    print("\n=== Example 8: Complete Workflow Scenario ===")
    print("""
    Scenario: Building a new product feature

    Step 1: Research Phase
    - Research team analyzes market trends
    - Data fetcher gathers competitor information
    - Pattern analyzer identifies key requirements

    Step 2: Development Phase
    - Architect designs the system
    - Implementer writes the code
    - Unit test writer creates tests
    - Integration test writer creates E2E tests

    Step 3: Quality Phase
    - Reviewer checks code quality
    - Security reviewer identifies vulnerabilities
    - Performance reviewer finds bottlenecks
    - Optimizer creates optimization plan
    """)

    return True


def run_all_examples():
    """Run all examples"""
    print("=" * 60)
    print("MULTI-AGENT SYSTEM - USAGE EXAMPLES")
    print("=" * 60)

    # Initialize orchestrator
    orchestrator = example_1_basic_status()

    # Run examples
    example_2_list_agents(orchestrator)
    example_3_research_team(orchestrator)
    example_4_development_team(orchestrator)
    example_5_quality_team(orchestrator)
    example_6_individual_agents(orchestrator)
    example_7_sub_agents(orchestrator)
    example_8_workflow_scenario(orchestrator)

    print("\n" + "=" * 60)
    print("EXAMPLES COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    run_all_examples()

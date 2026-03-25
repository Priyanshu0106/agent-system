"""
Corporate Examples - Demonstrating FAANG-Style Agent Organization
Shows real-world use cases and workflows
"""

from corporate_orchestrator import CorporateOrchestrator


def example_1_view_org_chart():
    """Example 1: View the organizational chart"""
    print("\n" + "="*80)
    print("EXAMPLE 1: Organizational Chart")
    print("="*80)

    corp = CorporateOrchestrator()
    chart = corp.get_organizational_chart()
    print(chart)

    status = corp.company_status()
    print(f"\n✅ Company Status:")
    print(f"   Total Agents: {status['total_agents']}")
    print(f"   Divisions: {status['divisions']}")


def example_2_ceo_makes_decision():
    """Example 2: CEO makes strategic decision"""
    print("\n" + "="*80)
    print("EXAMPLE 2: CEO Strategic Decision")
    print("="*80)

    corp = CorporateOrchestrator()

    decision = corp.make_executive_decision(
        situation="Should we expand into AI services market?",
        options=[
            "Option A: Aggressive expansion ($50M investment)",
            "Option B: Conservative approach ($10M investment)",
            "Option C: Wait and observe the market"
        ]
    )

    print(f"\n📊 Decision Made by: {decision['authority']}")
    print(f"   Level: {decision['level']}")
    print(f"   Status: {decision['status']}")
    print(f"   Decision Content: {decision['decision']}")


def example_3_approve_initiative():
    """Example 3: CEO approves major initiative"""
    print("\n" + "="*80)
    print("EXAMPLE 3: CEO Initiative Approval")
    print("="*80)

    corp = CorporateOrchestrator()

    approval = corp.approve_major_initiative(
        initiative="Build Enterprise AI Platform",
        budget=25_000_000,
        roi_target=100_000_000
    )

    print(f"\n💰 Initiative Approval:")
    print(f"   Approved by: {approval['authority']}")
    print(f"   Budget: ${approval['approval']['budget']:,}")
    print(f"   Expected ROI: ${approval['approval']['expected_roi']:,}")
    print(f"   Status: {approval['status']}")


def example_4_coordination_manager():
    """Example 4: Coordination Manager orchestrates operation"""
    print("\n" + "="*80)
    print("EXAMPLE 4: Multi-Team Coordination")
    print("="*80)

    corp = CorporateOrchestrator()

    coordination = corp.coordinate_company_operation(
        operation="Launch AI Research Initiative",
        teams=["research", "development", "quality"]
    )

    print(f"\n🔄 Coordination Results:")
    print(f"   Orchestrated by: {coordination['authority']}")
    print(f"   Operation: {coordination['operation']}")
    print(f"   Teams Involved: {coordination['teams_involved']}")
    print(f"   Status: {coordination['status']}")


def example_5_resource_allocation():
    """Example 5: Coordination Manager allocates resources"""
    print("\n" + "="*80)
    print("EXAMPLE 5: Resource Allocation")
    print("="*80)

    corp = CorporateOrchestrator()

    requirements = {
        "researchers": 5,
        "engineers": 10,
        "qa_specialists": 3,
        "budget": 500_000
    }

    available = {
        "researchers": 8,
        "engineers": 15,
        "qa_specialists": 5,
        "budget": 2_000_000
    }

    allocation = corp.allocate_company_resources(
        requirements=requirements,
        resources=available
    )

    print(f"\n📦 Resource Allocation:")
    print(f"   Allocated by: {allocation['authority']}")
    print(f"   Requirements: {requirements}")
    print(f"   Available: {available}")
    print(f"   Status: {allocation['status']}")


def example_6_prompt_optimization():
    """Example 6: Prompt Engineering Agent optimizes prompts"""
    print("\n" + "="*80)
    print("EXAMPLE 6: Prompt Optimization")
    print("="*80)

    corp = CorporateOrchestrator()

    optimization = corp.optimize_prompt(
        task="Analyze customer sentiment from reviews",
        current_prompt="Look at this review and tell me if it's positive or negative"
    )

    print(f"\n🧠 Prompt Optimization:")
    print(f"   Division: {optimization['division']}")
    print(f"   Task: {optimization['optimization']['task']}")
    print(f"   Model: {optimization['optimization']['model']}")
    print(f"   Status: {optimization['status']}")


def example_7_few_shot_prompt():
    """Example 7: Design few-shot learning prompt"""
    print("\n" + "="*80)
    print("EXAMPLE 7: Few-Shot Prompt Design")
    print("="*80)

    corp = CorporateOrchestrator()

    examples = [
        ("Amazing product, highly recommend!", "positive"),
        ("Worst purchase ever, total waste", "negative"),
        ("It's okay, nothing special", "neutral"),
        ("Exceeded expectations, very happy!", "positive")
    ]

    design = corp.design_few_shot_prompt(
        task="Sentiment analysis",
        examples=examples
    )

    print(f"\n📚 Few-Shot Prompt Design:")
    print(f"   Division: {design['division']}")
    print(f"   Task: {design['design']['task']}")
    print(f"   Examples: {design['design']['example_count']}")
    print(f"   Status: {design['status']}")


def example_8_web_scraping():
    """Example 8: Web Scraper gathers data"""
    print("\n" + "="*80)
    print("EXAMPLE 8: Web Data Gathering")
    print("="*80)

    corp = CorporateOrchestrator()

    scrape = corp.scrape_website(
        url="https://example-market-data.com/prices",
        data_type="structured"
    )

    print(f"\n🕷️ Web Data Gathering:")
    print(f"   Division: {scrape['division']}")
    print(f"   URL: {scrape['scrape_result']['url']}")
    print(f"   Data Type: {scrape['scrape_result']['data_type']}")
    print(f"   Status: {scrape['status']}")


def example_9_data_aggregation():
    """Example 9: Aggregate data from multiple sources"""
    print("\n" + "="*80)
    print("EXAMPLE 9: Multi-Source Data Aggregation")
    print("="*80)

    corp = CorporateOrchestrator()

    sources = [
        "https://source1.com/data",
        "https://source2.com/api",
        "https://source3.com/feed"
    ]

    aggregation = corp.aggregate_web_data(
        urls=sources,
        aggregation_type="merge_deduplicate"
    )

    print(f"\n📊 Data Aggregation:")
    print(f"   Division: {aggregation['division']}")
    print(f"   Sources: {aggregation['aggregation']['source_count']}")
    print(f"   Type: {aggregation['aggregation']['aggregation_type']}")
    print(f"   Status: {aggregation['status']}")


def example_10_department_operations():
    """Example 10: Department head operations"""
    print("\n" + "="*80)
    print("EXAMPLE 10: Department Operations")
    print("="*80)

    corp = CorporateOrchestrator()

    # Research Division
    research = corp.research_division_initiative(
        research_goal="Develop new AI safety protocols"
    )
    print(f"\n🔬 Research Division:")
    print(f"   Division: {research['division']}")
    print(f"   Goal: {research['goal']}")
    print(f"   Authority: {research['authority']}")
    print(f"   Status: {research['status']}")

    # Engineering Division
    engineering = corp.development_division_project(
        project="AI Platform v2.0",
        requirements="Scalable, secure, high-performance platform"
    )
    print(f"\n⚙️ Engineering Division:")
    print(f"   Division: {engineering['division']}")
    print(f"   Project: {engineering['project']}")
    print(f"   Authority: {engineering['authority']}")
    print(f"   Status: {engineering['status']}")

    # Quality Division
    quality = corp.quality_division_audit(
        audit_scope="Platform security and performance",
        focus_areas=["Security", "Performance", "Reliability"]
    )
    print(f"\n✅ Quality Division:")
    print(f"   Division: {quality['division']}")
    print(f"   Scope: {quality['audit_scope']}")
    print(f"   Authority: {quality['authority']}")
    print(f"   Status: {quality['status']}")


def example_11_position_authority():
    """Example 11: Check position authority and reporting"""
    print("\n" + "="*80)
    print("EXAMPLE 11: Position Authority & Reporting")
    print("="*80)

    corp = CorporateOrchestrator()

    positions = ["ceo", "coordination_manager", "prompt_engineering_agent"]

    for pos in positions:
        auth_info = corp.get_position_authority(pos)
        print(f"\n📍 Position: {pos.upper()}")
        print(f"   Title: {auth_info['department_info']['title']}")
        print(f"   Level: {auth_info['hierarchy_level']}")
        print(f"   Reports To: {auth_info['department_info']['reports_to']}")
        print(f"   Manages: {auth_info['direct_reports']}")


def example_12_workflow_scenario():
    """Example 12: Complete workflow scenario"""
    print("\n" + "="*80)
    print("EXAMPLE 12: Complete Workflow Scenario")
    print("="*80)

    print("""
    Scenario: Company wants to analyze market trends and develop new product

    Step 1: CEO Sets Strategy
    ─────────────────────────────────────────────────────────
    CEO makes strategic decision to enter new market
      → Approves $5M research budget
      → Approves $10M development budget
      → Sets 6-month timeline

    Step 2: Coordination Manager Orchestrates
    ─────────────────────────────────────────────────────────
    Coord Manager receives directive from CEO
      → Coordinates Research Division (data gathering)
      → Coordinates Engineering Division (product design)
      → Coordinates Quality Division (standards)
      → Allocates 15 researchers, 25 engineers, 10 QA

    Step 3: Specialized Agents Execute
    ─────────────────────────────────────────────────────────
    Prompt Engineering Agent:
      → Optimizes market analysis prompts
      → Creates few-shot examples from historical data
      → Designs chain-of-thought for complex analysis

    Web Scraper Agent:
      → Gathers data from 10+ market sources
      → Aggregates competitor information
      → Monitors industry trends in real-time

    Step 4: Department Heads Manage
    ─────────────────────────────────────────────────────────
    Research SVP:
      → Leads market research initiative
      → Manages data analysis teams
      → Synthesizes findings

    Engineering SVP:
      → Leads product development
      → Manages architecture and implementation
      → Ensures on-schedule delivery

    Quality SVP:
      → Leads quality assurance
      → Audits product security
      → Ensures performance standards

    Step 5: Teams Execute
    ─────────────────────────────────────────────────────────
    Research Team:
      → Gathers market data
      → Analyzes trends
      → Produces competitive analysis

    Development Team:
      → Designs product architecture
      → Implements features
      → Tests thoroughly

    Quality Team:
      → Performs security audit
      → Performance testing
      → Compliance verification

    Step 6: Results to CEO
    ─────────────────────────────────────────────────────────
    Coordination Manager reports to CEO:
      ✅ Market research complete
      ✅ Product designed and implemented
      ✅ Quality verified
      ✅ Ready for launch

    CEO Decision:
      → Approves product launch
      → Authorizes marketing budget
      → Sets go-to-market strategy
    """)


def run_all_examples():
    """Run all corporate examples"""
    print("\n" + "╔" + "="*78 + "╗")
    print("║" + " "*20 + "CORPORATE STRUCTURE - USAGE EXAMPLES" + " "*24 + "║")
    print("║" + " "*15 + "FAANG-Style Agent Organization with Hierarchy" + " "*19 + "║")
    print("╚" + "="*78 + "╝")

    example_1_view_org_chart()
    example_2_ceo_makes_decision()
    example_3_approve_initiative()
    example_4_coordination_manager()
    example_5_resource_allocation()
    example_6_prompt_optimization()
    example_7_few_shot_prompt()
    example_8_web_scraping()
    example_9_data_aggregation()
    example_10_department_operations()
    example_11_position_authority()
    example_12_workflow_scenario()

    print("\n" + "╔" + "="*78 + "╗")
    print("║" + " "*25 + "ALL EXAMPLES COMPLETE" + " "*32 + "║")
    print("╚" + "="*78 + "╝\n")


if __name__ == "__main__":
    run_all_examples()

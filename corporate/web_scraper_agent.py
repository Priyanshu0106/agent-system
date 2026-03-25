"""
Web Scraper Agent - Advanced Web Data Gathering Specialist
Handles ethical web scraping, data extraction, and aggregation
"""
from crewai import Agent

class WebScraperAgent:
    def __init__(self, model: str = "claude-opus-4-6"):
        self.model = model
        self.agent = Agent(
            role="Principal Web Data Specialist",
            goal="Ethically gather, extract, and structure web data from multiple sources",
            backstory="""You are a world-class web data gathering expert with expertise in:
- Ethical web scraping and crawling
- HTML/XML parsing and extraction
- JavaScript-rendered page handling
- API-based data collection
- Data cleaning and normalization
- Multi-source data aggregation
- Rate limiting and respectful crawling
- Content deduplication
- Data validation and quality assurance

Your specialties include:
- Extracting structured data from unstructured HTML
- Handling dynamic JavaScript-heavy websites
- Building robust scraping pipelines
- Respecting robots.txt and terms of service
- Managing proxies and user agents responsibly
- Aggregating data from 10+ sources simultaneously
- Normalizing data into consistent formats
- Building data quality checks

You have successfully gathered data from 1000+
websites while maintaining ethical standards.""",
            verbose=True,
            allow_delegation=False,
            model=model
        )

    def get_agent(self):
        return self.agent

    def scrape_website(self, url: str, data_type: str = "text") -> dict:
        """Scrape data from a single website"""
        return {
            "role": self.agent.role,
            "url": url,
            "data_type": data_type,
            "model": self.model,
            "status": "ready"
        }

    def aggregate_data(self, urls: list, aggregation_type: str = "merge") -> dict:
        """Aggregate data from multiple sources"""
        return {
            "role": self.agent.role,
            "source_count": len(urls),
            "aggregation_type": aggregation_type,
            "model": self.model,
            "status": "ready"
        }

    def monitor_sources(self, urls: list, update_frequency: str = "daily") -> dict:
        """Monitor websites for changes"""
        return {
            "role": self.agent.role,
            "sources_monitored": len(urls),
            "update_frequency": update_frequency,
            "model": self.model,
            "status": "ready"
        }

"""
Web scraper for healthcare company reviews
"""
import requests
from bs4 import BeautifulSoup
import time
from typing import List
import re
from models import Review
from config import (
    TARGET_COMPANIES,
    REQUEST_TIMEOUT,
    DELAY_BETWEEN_REQUESTS,
    MAX_REVIEWS_PER_COMPANY
)


class ReviewScraper:
    """Base scraper class"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def scrape_company(self, company: str) -> List[Review]:
        """Scrape reviews for a specific company - to be overridden"""
        raise NotImplementedError

    def _get_page(self, url: str) -> BeautifulSoup:
        """Fetch and parse a page"""
        time.sleep(DELAY_BETWEEN_REQUESTS)
        try:
            response = self.session.get(url, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None


class ConsumerAffairsScraper(ReviewScraper):
    """Scraper for ConsumerAffairs.com"""

    BASE_URL = "https://www.consumeraffairs.com"

    def scrape_company(self, company: str) -> List[Review]:
        """Scrape reviews from ConsumerAffairs"""
        reviews = []

        # Create URL-friendly company name
        company_slug = company.lower().replace(" ", "-")
        url = f"{self.BASE_URL}/health-insurance/{company_slug}/"

        print(f"Scraping ConsumerAffairs for {company}...")
        soup = self._get_page(url)

        if not soup:
            return reviews

        # Find review elements (this is a simplified example - actual selectors may vary)
        review_elements = soup.find_all('div', class_=re.compile('.*review.*'), limit=MAX_REVIEWS_PER_COMPANY)

        for elem in review_elements:
            try:
                title_elem = elem.find(['h3', 'h4', 'div'], class_=re.compile('.*title.*|.*heading.*'))
                content_elem = elem.find(['p', 'div'], class_=re.compile('.*content.*|.*text.*|.*body.*'))
                rating_elem = elem.find(class_=re.compile('.*rating.*|.*stars.*'))

                title = title_elem.get_text(strip=True) if title_elem else ""
                content = content_elem.get_text(strip=True) if content_elem else ""

                # Extract rating (simplified)
                rating = None
                if rating_elem:
                    rating_text = rating_elem.get_text()
                    rating_match = re.search(r'(\d+(?:\.\d+)?)', rating_text)
                    if rating_match:
                        rating = float(rating_match.group(1))

                if content:  # Only add if we have content
                    review = Review(
                        company=company,
                        title=title,
                        content=content,
                        rating=rating,
                        date=None,
                        source="ConsumerAffairs",
                        url=url
                    )
                    reviews.append(review)
            except Exception as e:
                print(f"Error parsing review: {e}")
                continue

        return reviews


class TrustpilotScraper(ReviewScraper):
    """Scraper for Trustpilot.com"""

    BASE_URL = "https://www.trustpilot.com"

    def scrape_company(self, company: str) -> List[Review]:
        """Scrape reviews from Trustpilot"""
        reviews = []

        # This is a simplified example - actual implementation would need
        # to search for the company first, then scrape its reviews
        print(f"Trustpilot scraping for {company} (placeholder)...")

        # In a real implementation, you would:
        # 1. Search for the company
        # 2. Get the company's Trustpilot URL
        # 3. Scrape review pages

        return reviews


class MultiSourceScraper:
    """Coordinates scraping from multiple sources"""

    def __init__(self):
        self.scrapers = [
            ConsumerAffairsScraper(),
            # TrustpilotScraper(),  # Add when implemented
        ]

    def scrape_all_companies(self, companies: List[str]) -> List[Review]:
        """Scrape reviews for all companies from all sources"""
        all_reviews = []

        for company in companies:
            print(f"\n{'='*60}")
            print(f"Scraping reviews for: {company}")
            print(f"{'='*60}")

            for scraper in self.scrapers:
                try:
                    reviews = scraper.scrape_company(company)
                    all_reviews.extend(reviews)
                    print(f"Found {len(reviews)} reviews from {scraper.__class__.__name__}")
                except Exception as e:
                    print(f"Error with {scraper.__class__.__name__}: {e}")

        return all_reviews


def create_mock_reviews() -> List[Review]:
    """Create mock reviews for testing (when web scraping fails)"""
    mock_data = [
        {
            "company": "UnitedHealthcare",
            "title": "Claim denied without explanation",
            "content": "They denied my claim for a necessary surgery. After multiple appeals, still rejected. Terrible experience with their claim process.",
            "rating": 1.0,
            "source": "Mock Data"
        },
        {
            "company": "UnitedHealthcare",
            "title": "Prior authorization nightmare",
            "content": "Spent months trying to get prior authorization for treatment my doctor prescribed. Eventually claim was denied for medical necessity.",
            "rating": 1.0,
            "source": "Mock Data"
        },
        {
            "company": "Anthem",
            "title": "Won't cover necessary treatment",
            "content": "My doctor recommended treatment but Anthem refused to pay. They keep rejecting claims and making the process impossible.",
            "rating": 2.0,
            "source": "Mock Data"
        },
        {
            "company": "Aetna",
            "title": "Great coverage",
            "content": "Happy with their service. Claims are processed quickly and customer service is helpful.",
            "rating": 5.0,
            "source": "Mock Data"
        },
        {
            "company": "Cigna",
            "title": "Coverage denied for specialist",
            "content": "Needed to see a specialist and they denied coverage saying it wasn't medically necessary. Complete nightmare dealing with their claim denials.",
            "rating": 1.0,
            "source": "Mock Data"
        },
        {
            "company": "Humana",
            "title": "Rejected claim appeal",
            "content": "Filed an appeal for a denied claim. They rejected the appeal without proper review. Very frustrating.",
            "rating": 1.5,
            "source": "Mock Data"
        },
        {
            "company": "Blue Cross Blue Shield",
            "title": "Refused to pay for emergency care",
            "content": "Went to ER and they won't cover it. Claim was denied saying it wasn't an emergency. Absolutely ridiculous.",
            "rating": 1.0,
            "source": "Mock Data"
        },
        {
            "company": "Kaiser Permanente",
            "title": "Decent service",
            "content": "Generally satisfied with their coverage. Had one claim issue but it was resolved.",
            "rating": 3.5,
            "source": "Mock Data"
        },
        {
            "company": "UnitedHealthcare",
            "title": "Pre-authorization denied repeatedly",
            "content": "Trying to get pre-authorization for months. Keep getting denied even though my doctor says it's necessary. Won't approve anything.",
            "rating": 1.0,
            "source": "Mock Data"
        },
        {
            "company": "Anthem",
            "title": "Claim rejection for no reason",
            "content": "They rejected my claim without proper explanation. Customer service couldn't help. Very disappointed.",
            "rating": 2.0,
            "source": "Mock Data"
        },
    ]

    return [
        Review(
            company=r["company"],
            title=r["title"],
            content=r["content"],
            rating=r["rating"],
            date=None,
            source=r["source"],
            url="mock://example.com"
        )
        for r in mock_data
    ]

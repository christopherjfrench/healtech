"""
Configuration settings for the healthcare review scraper
"""

# Target healthcare insurance companies
TARGET_COMPANIES = [
    "UnitedHealthcare",
    "Anthem",
    "Aetna",
    "Cigna",
    "Humana",
    "Blue Cross Blue Shield",
    "Kaiser Permanente",
    "Centene",
    "Molina Healthcare",
    "WellCare",
]

# Keywords to identify claim denial complaints
CLAIM_DENIAL_KEYWORDS = [
    "denied claim",
    "claim denied",
    "rejected claim",
    "claim rejection",
    "won't cover",
    "refused to pay",
    "coverage denied",
    "appeal denied",
    "claim appeal",
    "pre-authorization denied",
    "prior authorization",
    "medical necessity",
    "out of network",
    "not covered",
    "won't approve",
]

# Review sources (domains to scrape)
REVIEW_SOURCES = [
    "consumeraffairs.com",
    "trustpilot.com",
    "bbb.org",
    "yelp.com",
]

# Scraping settings
MAX_REVIEWS_PER_COMPANY = 100
REQUEST_TIMEOUT = 10
DELAY_BETWEEN_REQUESTS = 2  # seconds

# Output settings
OUTPUT_DIR = "output"
DATA_FILE = "reviews_data.json"
REPORT_FILE = "satisfaction_report.txt"

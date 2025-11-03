# Healthcare Review Scraper

A Python application that scrapes and analyzes online reviews of healthcare insurance companies to identify which ones have the worst customer satisfaction, specifically regarding claim denials.

## Features

- **Multi-Source Scraping**: Collects reviews from multiple review platforms
- **Claim Denial Detection**: Automatically identifies reviews mentioning claim denials using keyword analysis
- **Sentiment Analysis**: Analyzes review sentiment to gauge customer satisfaction
- **Company Rankings**: Ranks healthcare companies by dissatisfaction score
- **Comprehensive Reporting**: Generates detailed reports showing the worst performers

## How It Works

1. **Scraping**: Collects reviews from various sources for major healthcare insurance companies
2. **Classification**: Identifies reviews that mention claim denials using keyword matching
3. **Analysis**: Performs sentiment analysis on review text
4. **Scoring**: Calculates a dissatisfaction score based on:
   - Claim denial rate (most heavily weighted)
   - Average sentiment score
   - Average star rating
5. **Ranking**: Ranks companies from worst to best customer satisfaction

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd healtech
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Download NLTK data for enhanced sentiment analysis:
```python
python -c "import nltk; nltk.download('punkt'); nltk.download('brown')"
```

## Usage

### Quick Start with Mock Data

To test the application with sample data:

```bash
python main.py --mock
```

### Live Scraping

To scrape real reviews from the web:

```bash
python main.py
```

### Advanced Options

```bash
# Analyze specific companies
python main.py --companies "UnitedHealthcare" "Anthem" "Aetna"

# Specify custom output directory
python main.py --mock --output ./results

# Use mock data for testing
python main.py --mock
```

### Command Line Arguments

- `--mock`: Use mock data instead of live scraping (useful for testing)
- `--companies`: List of specific companies to analyze (default: all configured companies)
- `--output`: Output directory for results (default: `./output`)

## Output Files

The application generates the following files in the output directory:

### 1. `reviews_data.json`
Complete database of all scraped and analyzed reviews in JSON format.

```json
[
  {
    "company": "UnitedHealthcare",
    "title": "Claim denied without explanation",
    "content": "They denied my claim...",
    "rating": 1.0,
    "date": null,
    "source": "ConsumerAffairs",
    "url": "https://...",
    "is_claim_denial": true,
    "sentiment_score": -0.85
  }
]
```

### 2. `satisfaction_report.txt`
Human-readable report with company rankings and statistics.

Example output:
```
================================================================================
HEALTHCARE COMPANY CUSTOMER SATISFACTION REPORT
Based on Claim Denial Reviews
================================================================================

Total Reviews Analyzed: 150
Companies Analyzed: 8

================================================================================
RANKINGS (Worst to Best)
================================================================================

1. UnitedHealthcare
   ──────────────────────────────────────────────────────────────────────────
   Dissatisfaction Score: 142.35/200
   Total Reviews: 45
   Claim Denial Reviews: 38
   Claim Denial Rate: 84.4%
   Average Rating: 1.8/5.0
   Average Sentiment: -0.65
```

## Configuration

Edit `config.py` to customize:

- **TARGET_COMPANIES**: List of healthcare companies to analyze
- **CLAIM_DENIAL_KEYWORDS**: Keywords used to identify claim denial reviews
- **REVIEW_SOURCES**: Websites to scrape reviews from
- **MAX_REVIEWS_PER_COMPANY**: Maximum number of reviews to scrape per company
- **DELAY_BETWEEN_REQUESTS**: Delay between HTTP requests (in seconds)

## Project Structure

```
healtech/
├── main.py              # Main application entry point
├── scraper.py           # Web scraping functionality
├── analyzer.py          # Sentiment analysis and ranking
├── models.py            # Data models and storage
├── config.py            # Configuration settings
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── output/              # Generated output files
    ├── reviews_data.json
    └── satisfaction_report.txt
```

## Algorithm Details

### Dissatisfaction Score Calculation

The dissatisfaction score ranges from 0-200 and is calculated as:

```
Score = (Claim Denial Rate × 100) +
        ((1 - Normalized Sentiment) × 50) +
        ((1 - Normalized Rating) × 50)
```

Where:
- **Claim Denial Rate**: Percentage of reviews mentioning claim denials (0-100 points)
- **Normalized Sentiment**: Sentiment score mapped from [-1,1] to [0,1] (0-50 points)
- **Normalized Rating**: Star rating mapped from [1,5] to [0,1] (0-50 points)

Higher scores indicate worse customer satisfaction.

### Claim Denial Detection

Reviews are classified as claim denial complaints if they contain keywords such as:
- "denied claim", "claim denied"
- "rejected claim", "claim rejection"
- "won't cover", "refused to pay"
- "coverage denied", "appeal denied"
- "pre-authorization denied"
- And more...

See `config.py` for the complete list.

## Limitations

- **Web Scraping**: Review site structures change frequently; scrapers may need updates
- **Rate Limiting**: Aggressive scraping may be rate-limited or blocked
- **Data Availability**: Some companies may have limited reviews on public platforms
- **Sentiment Analysis**: Basic sentiment analysis may not catch all nuances
- **Mock Data**: For demonstration purposes, mock data is provided

## Legal & Ethical Considerations

- Always respect websites' `robots.txt` and Terms of Service
- Implement appropriate delays between requests
- Do not overwhelm servers with excessive requests
- Use data responsibly and ethically
- Consider using official APIs when available

## Future Enhancements

- [ ] Add more review sources (Yelp, BBB, Trustpilot)
- [ ] Implement more sophisticated NLP for sentiment analysis
- [ ] Add trend analysis over time
- [ ] Create web dashboard for visualizations
- [ ] Add machine learning for better classification
- [ ] Implement caching and incremental updates
- [ ] Add support for exporting to CSV/Excel

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## License

This project is provided as-is for educational and research purposes.

## Disclaimer

This tool is for informational and research purposes only. The rankings and scores are based on publicly available review data and may not represent complete or unbiased assessments of healthcare companies. Always conduct thorough research when choosing a healthcare provider.

#!/usr/bin/env python3
"""
Healthcare Review Scraper - Main Application
Scrapes and analyzes reviews to identify healthcare companies with
the worst customer satisfaction regarding claim denials.
"""
import argparse
import os
import sys
from datetime import datetime

from models import ReviewDatabase
from scraper import MultiSourceScraper, create_mock_reviews
from analyzer import ReviewAnalyzer, CompanyRanker
from config import TARGET_COMPANIES, OUTPUT_DIR, DATA_FILE, REPORT_FILE


def setup_output_directory():
    """Create output directory if it doesn't exist"""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Created output directory: {OUTPUT_DIR}")


def scrape_reviews(companies, use_mock=False):
    """Scrape reviews from multiple sources"""
    print("\n" + "="*80)
    print("STARTING REVIEW SCRAPING")
    print("="*80 + "\n")

    if use_mock:
        print("Using mock data for demonstration...")
        reviews = create_mock_reviews()
        print(f"Loaded {len(reviews)} mock reviews")
    else:
        scraper = MultiSourceScraper()
        reviews = scraper.scrape_all_companies(companies)
        print(f"\nTotal reviews scraped: {len(reviews)}")

    return reviews


def analyze_reviews(reviews):
    """Analyze reviews for sentiment and claim denials"""
    print("\n" + "="*80)
    print("ANALYZING REVIEWS")
    print("="*80 + "\n")

    analyzer = ReviewAnalyzer()
    analyzed_reviews = analyzer.analyze_reviews(reviews)

    claim_denial_count = sum(1 for r in analyzed_reviews if r.is_claim_denial)
    print(f"Reviews analyzed: {len(analyzed_reviews)}")
    print(f"Claim denial reviews identified: {claim_denial_count}")

    return analyzed_reviews


def generate_rankings(reviews):
    """Generate company rankings"""
    print("\n" + "="*80)
    print("GENERATING RANKINGS")
    print("="*80 + "\n")

    ranker = CompanyRanker(reviews)
    rankings = ranker.rank_companies()

    print(f"Companies ranked: {len(rankings)}\n")

    return ranker, rankings


def save_results(db, ranker, output_path):
    """Save results to files"""
    print("\n" + "="*80)
    print("SAVING RESULTS")
    print("="*80 + "\n")

    # Save reviews database
    data_path = os.path.join(output_path, DATA_FILE)
    db.filepath = data_path
    db.save()
    print(f"✓ Reviews data saved to: {data_path}")

    # Generate and save report
    report = ranker.generate_report()
    report_path = os.path.join(output_path, REPORT_FILE)
    with open(report_path, 'w') as f:
        f.write(report)
    print(f"✓ Report saved to: {report_path}")

    return report


def main():
    """Main application entry point"""
    parser = argparse.ArgumentParser(
        description='Scrape and analyze healthcare company reviews for claim denial complaints'
    )
    parser.add_argument(
        '--mock',
        action='store_true',
        help='Use mock data instead of scraping (for testing)'
    )
    parser.add_argument(
        '--companies',
        nargs='+',
        help='Specific companies to analyze (default: all configured companies)'
    )
    parser.add_argument(
        '--output',
        default=OUTPUT_DIR,
        help=f'Output directory (default: {OUTPUT_DIR})'
    )

    args = parser.parse_args()

    # Setup
    setup_output_directory()
    companies = args.companies if args.companies else TARGET_COMPANIES

    print("\n" + "="*80)
    print("HEALTHCARE REVIEW SCRAPER")
    print("="*80)
    print(f"Target Companies: {len(companies)}")
    print(f"Mode: {'Mock Data' if args.mock else 'Live Scraping'}")
    print(f"Output Directory: {args.output}")
    print("="*80)

    try:
        # Step 1: Scrape reviews
        reviews = scrape_reviews(companies, use_mock=args.mock)

        if not reviews:
            print("\n⚠ No reviews found. Try using --mock flag for demo data.")
            return 1

        # Step 2: Analyze reviews
        analyzed_reviews = analyze_reviews(reviews)

        # Step 3: Store in database
        db = ReviewDatabase()
        db.reviews = analyzed_reviews

        # Step 4: Generate rankings
        ranker, rankings = generate_rankings(analyzed_reviews)

        # Step 5: Save results
        report = save_results(db, ranker, args.output)

        # Step 6: Display summary
        print("\n" + "="*80)
        print("SUMMARY")
        print("="*80 + "\n")
        print(report)

        print("\n" + "="*80)
        print("✓ ANALYSIS COMPLETE")
        print("="*80)

        return 0

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return 1
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())

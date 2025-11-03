#!/bin/bash
# Convenience script to run the healthcare review scraper

echo "Healthcare Review Scraper"
echo "========================="
echo ""
echo "1. Run with mock data (recommended for testing)"
echo "2. Run with live web scraping"
echo ""
read -p "Select option (1 or 2): " choice

case $choice in
    1)
        echo "Running with mock data..."
        python main.py --mock
        ;;
    2)
        echo "Running with live web scraping..."
        echo "Note: This may take several minutes..."
        python main.py
        ;;
    *)
        echo "Invalid option. Please run again and select 1 or 2."
        exit 1
        ;;
esac

echo ""
echo "Results saved in ./output/ directory:"
echo "  - reviews_data.json: Complete review database"
echo "  - satisfaction_report.txt: Customer satisfaction report"
echo ""
echo "To view the report:"
echo "  cat output/satisfaction_report.txt"

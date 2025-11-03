"""
Sentiment analysis and review classification
"""
from typing import List, Dict
from models import Review
from config import CLAIM_DENIAL_KEYWORDS
import re


class ReviewAnalyzer:
    """Analyzes reviews for claim denial mentions and sentiment"""

    def __init__(self):
        self.claim_keywords = CLAIM_DENIAL_KEYWORDS

    def is_claim_denial_review(self, review: Review) -> bool:
        """Check if review mentions claim denials"""
        text = (review.title + " " + review.content).lower()

        # Check for claim denial keywords
        for keyword in self.claim_keywords:
            if keyword.lower() in text:
                return True

        return False

    def calculate_sentiment_score(self, review: Review) -> float:
        """
        Calculate sentiment score for a review
        Returns: -1.0 (most negative) to 1.0 (most positive)
        """
        try:
            from textblob import TextBlob

            text = review.title + " " + review.content
            blob = TextBlob(text)
            return blob.sentiment.polarity

        except ImportError:
            # Fallback to rating-based sentiment if TextBlob is not available
            if review.rating is not None:
                # Convert rating (1-5) to sentiment (-1 to 1)
                return (review.rating - 3) / 2

            # Simple keyword-based sentiment
            text = (review.title + " " + review.content).lower()
            negative_words = ['terrible', 'awful', 'horrible', 'worst', 'denied', 'rejected', 'refused', 'nightmare', 'frustrating', 'disappointed', 'bad', 'poor']
            positive_words = ['great', 'excellent', 'amazing', 'wonderful', 'best', 'approved', 'helpful', 'satisfied', 'good']

            negative_count = sum(1 for word in negative_words if word in text)
            positive_count = sum(1 for word in positive_words if word in text)

            if negative_count + positive_count == 0:
                return 0.0

            return (positive_count - negative_count) / (positive_count + negative_count)

    def analyze_review(self, review: Review) -> Review:
        """Analyze a single review"""
        review.is_claim_denial = self.is_claim_denial_review(review)
        review.sentiment_score = self.calculate_sentiment_score(review)
        return review

    def analyze_reviews(self, reviews: List[Review]) -> List[Review]:
        """Analyze a list of reviews"""
        return [self.analyze_review(review) for review in reviews]


class CompanyRanker:
    """Ranks companies by customer satisfaction"""

    def __init__(self, reviews: List[Review]):
        self.reviews = reviews

    def get_company_stats(self, company: str) -> Dict:
        """Calculate statistics for a company"""
        company_reviews = [r for r in self.reviews if r.company == company]

        if not company_reviews:
            return None

        claim_denial_reviews = [r for r in company_reviews if r.is_claim_denial]

        # Calculate average rating
        ratings = [r.rating for r in company_reviews if r.rating is not None]
        avg_rating = sum(ratings) / len(ratings) if ratings else 0

        # Calculate average sentiment
        sentiments = [r.sentiment_score for r in company_reviews]
        avg_sentiment = sum(sentiments) / len(sentiments) if sentiments else 0

        # Calculate claim denial rate
        claim_denial_rate = len(claim_denial_reviews) / len(company_reviews) if company_reviews else 0

        # Calculate dissatisfaction score (higher = worse)
        # Weighs claim denial rate heavily, then sentiment and rating
        dissatisfaction_score = (
            claim_denial_rate * 100 +  # 0-100 points for denial rate
            (1 - (avg_sentiment + 1) / 2) * 50 +  # 0-50 points for sentiment
            (1 - avg_rating / 5) * 50 if avg_rating > 0 else 25  # 0-50 points for rating
        )

        return {
            'company': company,
            'total_reviews': len(company_reviews),
            'claim_denial_reviews': len(claim_denial_reviews),
            'claim_denial_rate': claim_denial_rate,
            'avg_rating': avg_rating,
            'avg_sentiment': avg_sentiment,
            'dissatisfaction_score': dissatisfaction_score,
        }

    def rank_companies(self) -> List[Dict]:
        """Rank all companies by dissatisfaction"""
        companies = list(set(r.company for r in self.reviews))
        stats = []

        for company in companies:
            company_stat = self.get_company_stats(company)
            if company_stat:
                stats.append(company_stat)

        # Sort by dissatisfaction score (highest first)
        stats.sort(key=lambda x: x['dissatisfaction_score'], reverse=True)

        return stats

    def generate_report(self) -> str:
        """Generate a text report of company rankings"""
        rankings = self.rank_companies()

        report = []
        report.append("="*80)
        report.append("HEALTHCARE COMPANY CUSTOMER SATISFACTION REPORT")
        report.append("Based on Claim Denial Reviews")
        report.append("="*80)
        report.append("")

        report.append(f"Total Reviews Analyzed: {len(self.reviews)}")
        report.append(f"Companies Analyzed: {len(rankings)}")
        report.append("")

        report.append("="*80)
        report.append("RANKINGS (Worst to Best)")
        report.append("="*80)
        report.append("")

        for i, stats in enumerate(rankings, 1):
            report.append(f"{i}. {stats['company']}")
            report.append(f"   {'─'*70}")
            report.append(f"   Dissatisfaction Score: {stats['dissatisfaction_score']:.2f}/200")
            report.append(f"   Total Reviews: {stats['total_reviews']}")
            report.append(f"   Claim Denial Reviews: {stats['claim_denial_reviews']}")
            report.append(f"   Claim Denial Rate: {stats['claim_denial_rate']*100:.1f}%")
            report.append(f"   Average Rating: {stats['avg_rating']:.2f}/5.0")
            report.append(f"   Average Sentiment: {stats['avg_sentiment']:.2f}")
            report.append("")

        report.append("="*80)
        report.append("WORST COMPANY FOR CUSTOMER SATISFACTION")
        report.append("="*80)

        if rankings:
            worst = rankings[0]
            report.append(f"Company: {worst['company']}")
            report.append(f"Dissatisfaction Score: {worst['dissatisfaction_score']:.2f}/200")
            report.append(f"Claim Denial Rate: {worst['claim_denial_rate']*100:.1f}%")
            report.append("")
            report.append("This company has the highest rate of claim denial complaints")
            report.append("and lowest customer satisfaction scores.")
        else:
            report.append("No data available")

        report.append("="*80)

        return "\n".join(report)

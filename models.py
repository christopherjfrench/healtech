"""
Data models for healthcare reviews
"""
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional
import json


@dataclass
class Review:
    """Represents a single customer review"""
    company: str
    title: str
    content: str
    rating: Optional[float]
    date: Optional[str]
    source: str
    url: str
    is_claim_denial: bool = False
    sentiment_score: float = 0.0

    def to_dict(self):
        """Convert to dictionary"""
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        """Create from dictionary"""
        return cls(**data)


class ReviewDatabase:
    """Simple JSON-based storage for reviews"""

    def __init__(self, filepath="reviews_data.json"):
        self.filepath = filepath
        self.reviews = []
        self.load()

    def load(self):
        """Load reviews from file"""
        try:
            with open(self.filepath, 'r') as f:
                data = json.load(f)
                self.reviews = [Review.from_dict(r) for r in data]
        except FileNotFoundError:
            self.reviews = []

    def save(self):
        """Save reviews to file"""
        with open(self.filepath, 'w') as f:
            json.dump([r.to_dict() for r in self.reviews], f, indent=2)

    def add_review(self, review: Review):
        """Add a review to the database"""
        self.reviews.append(review)

    def get_reviews_by_company(self, company: str):
        """Get all reviews for a specific company"""
        return [r for r in self.reviews if r.company.lower() == company.lower()]

    def get_claim_denial_reviews(self, company: str = None):
        """Get reviews related to claim denials"""
        reviews = self.reviews if not company else self.get_reviews_by_company(company)
        return [r for r in reviews if r.is_claim_denial]

    def get_all_companies(self):
        """Get list of all companies in database"""
        return list(set(r.company for r in self.reviews))

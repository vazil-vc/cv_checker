"""Utilities for cleaning text and extracting keywords."""

from __future__ import annotations

import re
from collections import Counter


STOP_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "has",
    "have",
    "in",
    "is",
    "it",
    "looking",
    "need",
    "of",
    "on",
    "or",
    "our",
    "preferred",
    "should",
    "that",
    "the",
    "their",
    "this",
    "to",
    "we",
    "with",
    "you",
    "your",
    "analyst",
    "building",
    "candidate",
    "communication",
    "experience",
    "junior",
    "preferred",
    "skills",
    "strong",
    "understand",
    "usage",
}


PHRASES = {
    "machine learning",
    "data analysis",
    "data visualization",
    "natural language processing",
    "rest api",
    "power bi",
    "microsoft excel",
    "project management",
    "software development",
    "version control",
}


def normalize_text(text: str) -> str:
    """Convert text to lowercase and replace punctuation with spaces."""
    lowered = text.lower()
    return re.sub(r"[^a-z0-9+#.]+", " ", lowered)


def tokenize(text: str) -> list[str]:
    """Split text into useful keyword tokens."""
    normalized = normalize_text(text)
    tokens = [token.strip(".,:;!?()[]{}") for token in normalized.split()]
    return [token for token in tokens if token not in STOP_WORDS and len(token) > 1]


def extract_keywords(text: str, limit: int = 25) -> list[str]:
    """Return important words and known phrases from the supplied text."""
    normalized = normalize_text(text)
    tokens = tokenize(text)
    counts = Counter(tokens)

    keywords = [phrase for phrase in sorted(PHRASES) if phrase in normalized]
    for word, _ in counts.most_common(limit):
        if word not in keywords:
            keywords.append(word)

    return keywords[:limit]

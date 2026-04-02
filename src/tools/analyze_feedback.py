import csv
import io
import json
import re
from collections import Counter
from typing import List, Tuple

from pydantic import BaseModel, Field


# Lightweight keyword-based sentiment — no external NLP dependencies needed
_POSITIVE_WORDS = frozenset([
    "great", "fantastic", "excellent", "amazing", "love", "awesome", "wonderful",
    "best", "happy", "pleased", "good", "solid", "smooth", "easy", "clear",
    "helpful", "impressive", "perfect", "outstanding", "brilliant", "superb",
    "generous", "painless", "productive", "saved", "game changer",
])
_NEGATIVE_WORDS = frozenset([
    "terrible", "horrible", "awful", "bad", "worst", "hate", "broken", "slow",
    "unusable", "frustrating", "disappointed", "poor", "unacceptable", "failed",
    "waste", "wasted", "crashes", "crash", "bug", "outdated", "confusing",
    "discrepancies", "outages", "hurting", "cut off", "overlap",
])


class AnalyzeFeedbackParams(BaseModel):
    csv_content: str = Field(description="The full CSV content as a string, including the header row and all data rows")
    feedback_column: str = Field(description="The name of the column containing customer feedback text, e.g. 'feedback', 'comment', 'review'")


def _score_sentiment(text: str) -> Tuple[str, float]:
    """Score sentiment using keyword matching. Returns (label, score)."""
    words = set(re.findall(r"[a-z']+", text.lower()))
    pos = len(words & _POSITIVE_WORDS)
    neg = len(words & _NEGATIVE_WORDS)
    score = pos - neg
    if score > 0:
        return "positive", float(score)
    elif score < 0:
        return "negative", float(score)
    return "neutral", 0.0


def _extract_themes(texts: List[str], top_n: int = 5) -> List[str]:
    """Extract common bigrams as themes from a list of texts."""
    bigrams: List[str] = []
    for text in texts:
        words = re.findall(r"[a-z]+", text.lower())
        bigrams.extend(f"{words[i]} {words[i+1]}" for i in range(len(words) - 1))
    counts = Counter(bigrams)
    return [phrase for phrase, _ in counts.most_common(top_n)]


async def analyze_feedback(params: AnalyzeFeedbackParams) -> str:
    """Analyze customer feedback sentiment from CSV data.
    Parses the CSV, classifies each feedback row as positive/negative/neutral,
    extracts key themes, and returns an aggregate summary with representative examples."""

    reader = csv.DictReader(io.StringIO(params.csv_content))

    fieldnames = reader.fieldnames or []
    if params.feedback_column not in fieldnames:
        return (
            f"Error: Column '{params.feedback_column}' not found in CSV. "
            f"Available columns: {', '.join(fieldnames)}"
        )

    rows = []
    for row in reader:
        text = (row.get(params.feedback_column) or "").strip()
        if not text:
            continue
        sentiment, score = _score_sentiment(text)
        rows.append({
            "text": text,
            "sentiment": sentiment,
            "score": score,
        })

    if not rows:
        return "Error: No non-empty feedback rows found in the provided CSV."

    total = len(rows)
    sentiment_groups = {"positive": [], "negative": [], "neutral": []}
    for r in rows:
        sentiment_groups[r["sentiment"]].append(r["text"])

    counts = {s: len(texts) for s, texts in sentiment_groups.items()}
    pcts = {s: round(100 * c / total, 1) for s, c in counts.items()}

    themes = {}
    for sentiment, texts in sentiment_groups.items():
        if texts:
            themes[sentiment] = _extract_themes(texts, top_n=5)

    examples = {}
    for sentiment, texts in sentiment_groups.items():
        examples[sentiment] = texts[:3]

    result = {
        "total_responses": total,
        "sentiment_distribution": {
            s: {"count": counts[s], "percentage": pcts[s]}
            for s in ["positive", "negative", "neutral"]
        },
        "themes_by_sentiment": themes,
        "representative_examples": examples,
    }

    return json.dumps(result, indent=2)

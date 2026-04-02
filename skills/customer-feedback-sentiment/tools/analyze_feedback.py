import csv
import io
import json
from collections import Counter
from typing import List

from pydantic import BaseModel, Field
from textblob import TextBlob


class AnalyzeFeedbackParams(BaseModel):
    csv_content: str = Field(description="The full CSV content as a string, including the header row and all data rows")
    feedback_column: str = Field(description="The name of the column containing customer feedback text, e.g. 'feedback', 'comment', 'review'")


def _classify_sentiment(polarity: float) -> str:
    """Classify a TextBlob polarity score into a sentiment label."""
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"


def _extract_themes(texts: List[str], top_n: int = 5) -> List[str]:
    """Extract the most common noun phrases as themes from a list of texts."""
    all_phrases: List[str] = []
    for text in texts:
        blob = TextBlob(text)
        all_phrases.extend([np.lower() for np in blob.noun_phrases])
    counts = Counter(all_phrases)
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
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        sentiment = _classify_sentiment(polarity)
        rows.append({
            "text": text,
            "sentiment": sentiment,
            "polarity": round(polarity, 3),
        })

    if not rows:
        return "Error: No non-empty feedback rows found in the provided CSV."

    total = len(rows)
    sentiment_groups = {"positive": [], "negative": [], "neutral": []}
    for r in rows:
        sentiment_groups[r["sentiment"]].append(r["text"])

    counts = {s: len(texts) for s, texts in sentiment_groups.items()}
    pcts = {s: round(100 * c / total, 1) for s, c in counts.items()}

    # Extract themes per sentiment category
    themes = {}
    for sentiment, texts in sentiment_groups.items():
        if texts:
            themes[sentiment] = _extract_themes(texts, top_n=5)

    # Pick representative examples (up to 3 per category)
    examples = {}
    for sentiment, texts in sentiment_groups.items():
        examples[sentiment] = texts[:3]

    # Build summary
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

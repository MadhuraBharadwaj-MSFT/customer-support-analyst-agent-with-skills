---
name: customer-feedback-sentiment
description: Analyzes customer feedback sentiment from CSV data. Accepts CSV content with a feedback text column, classifies each row as positive/negative/neutral, and returns an aggregate summary with key themes and actionable insights. Use when the user wants to understand customer sentiment from survey data, support tickets, reviews, or any feedback dataset.
compatibility: Requires the analyze_feedback tool (available when hosted as a skill-function-app). For local use, install textblob.
metadata:
  author: madhura
  version: "0.1"
---

# Customer Feedback Sentiment Analysis Skill

Use this skill to analyze customer feedback sentiment from CSV data.

## When To Use

- User provides CSV data containing customer feedback text
- User asks about customer sentiment, satisfaction trends, or feedback themes
- User wants a summary of positive vs. negative feedback patterns

## Step-by-step Instructions

1. **Identify the CSV data**: The user will provide CSV content (pasted or from a file). Look for a column containing free-text customer feedback.
2. **Identify the feedback column**: Ask the user which column contains the feedback text if it's ambiguous. Common names: `feedback`, `comment`, `review`, `text`, `description`, `message`.
3. **Call the `analyze_feedback` tool**: Pass the full CSV content and the feedback column name.
4. **Present the results** in a clear summary:
   - Overall sentiment distribution (% positive, negative, neutral)
   - Top themes by sentiment category
   - Representative quotes from each category
   - 2-3 actionable recommendations

## Guidelines

- Always use the `analyze_feedback` tool — do not classify sentiment yourself
- Note small sample sizes (< 10 rows) in your analysis
- Present specific numbers and percentages
- End with actionable recommendations

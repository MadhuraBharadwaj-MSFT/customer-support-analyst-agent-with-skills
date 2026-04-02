---
name: customer-feedback-sentiment
description: Analyzes customer feedback sentiment from CSV data. Accepts CSV content with a feedback text column, classifies each row as positive/negative/neutral/mixed, and returns an aggregate summary with key themes. Use when the user wants to understand customer sentiment from survey data, support tickets, reviews, or any feedback dataset.
compatibility: Requires the analyze_feedback tool. Supports CSV with a text column containing customer feedback.
metadata:
  author: madhura
  version: "0.1"
---

# Customer Feedback Sentiment Analysis Skill

Use this skill to analyze customer feedback sentiment from CSV data. The skill processes feedback text, classifies sentiment, extracts key themes, and returns actionable insights.

## When To Use

- User provides a CSV file or CSV content with customer feedback
- User asks about customer sentiment, satisfaction trends, or feedback themes
- User wants a summary of positive/negative feedback patterns

## Step-by-step Instructions

1. **Identify the CSV data**: The user will provide CSV content (pasted text or file contents). Look for a column containing free-text customer feedback.
2. **Identify the feedback column**: Ask the user which column contains the feedback text if it's ambiguous. Common column names: `feedback`, `comment`, `review`, `text`, `description`, `message`.
3. **Call the `analyze_feedback` tool**: Pass the CSV content and the feedback column name. The tool will:
   - Parse the CSV
   - Classify each row's sentiment (positive, negative, neutral, mixed)
   - Extract key themes from the feedback
   - Compute aggregate statistics
4. **Present the results**: Format the tool output into a clear summary including:
   - Overall sentiment distribution (% positive, negative, neutral, mixed)
   - Top themes by sentiment category
   - Notable quotes or examples from each category
   - Actionable recommendations based on the patterns

## Example Usage

User: "Here's our Q1 customer feedback CSV, can you analyze the sentiment?"

→ Identify the feedback column, call `analyze_feedback`, present a structured summary.

## Guidelines

- Always use the `analyze_feedback` tool — do not attempt to classify sentiment yourself
- If the CSV has fewer than 5 rows, still run the analysis but note the small sample size
- If no clear feedback text column exists, ask the user to clarify
- Present results with specific numbers and percentages, not vague language
- Include representative quotes from each sentiment category
- End with 2-3 actionable recommendations based on the analysis

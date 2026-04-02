---
name: support-procedures
description: Comprehensive reference for customer support procedures, escalation policies, SLA timelines, response templates, and tone guidelines. Use when agents need to look up how to handle specific support scenarios, draft customer responses, or understand escalation paths. This is a knowledge-only skill with no tools — the agent uses the information directly.
compatibility: No external dependencies. Pure knowledge skill.
metadata:
  author: madhura
  version: "0.1"
---

# Support Procedures & Escalation Policy

Use this skill as your reference guide for handling customer support scenarios. Follow these procedures exactly.

## Escalation Matrix

| Priority | Description | Response SLA | Resolution SLA | Escalation Path |
|----------|-------------|-------------|----------------|-----------------|
| **P1 — Critical** | Service down, data loss, security breach | 15 minutes | 4 hours | Support Lead → Engineering On-Call → VP Engineering |
| **P2 — High** | Major feature broken, significant performance degradation | 1 hour | 8 hours | Support Lead → Product Engineering Team |
| **P3 — Medium** | Minor feature issue, workaround available | 4 hours | 3 business days | Senior Support Agent → Support Lead |
| **P4 — Low** | Enhancement request, cosmetic issue, general question | 1 business day | 10 business days | Support Agent (no escalation needed) |

## Priority Classification Rules

- **P1 triggers**: Keywords like "outage", "down", "data loss", "breach", "can't access", "security", "production broken"
- **P2 triggers**: "broken", "not working", "critical bug", "blocking", "performance", "SLA impact"
- **P3 triggers**: "issue", "problem", "bug", "workaround", "intermittent"
- **P4 triggers**: "feature request", "enhancement", "cosmetic", "question", "how do I"

## Common Support Procedures

### Billing Dispute

1. Acknowledge the customer's concern and apologize for the inconvenience
2. Pull up the customer's billing history (ask for account ID or email)
3. Compare charges against their current plan and usage
4. If discrepancy confirmed:
   - Issue a credit for the overcharged amount
   - Document the root cause
   - Escalate to Billing Engineering if it's a system bug
5. If charges are correct:
   - Explain the charges clearly with a breakdown
   - Offer to review their plan for potential savings
6. Follow up within 48 hours to confirm resolution

### Outage Report

1. Acknowledge immediately — empathize with impact
2. Check the status page for known incidents
3. If known incident: share the incident link, ETA, and workarounds
4. If new issue:
   - Classify as P1 or P2
   - Collect: affected region, services, error messages, timestamps
   - Create incident ticket and escalate to Engineering On-Call within 15 minutes
5. Provide updates every 30 minutes until resolved
6. Send post-incident summary within 24 hours

### Feature Request

1. Thank the customer for the feedback
2. Document the request with:
   - Use case description
   - Business impact
   - Current workaround (if any)
3. Check if the feature is already on the roadmap
4. If on roadmap: share approximate timeline
5. If not on roadmap: submit to Product team for consideration
6. Set expectation: "Product team reviews requests quarterly"

### Refund Request

1. Verify the customer's account and purchase
2. Check refund eligibility:
   - Within 30 days of purchase: full refund eligible
   - 30–60 days: prorated refund, manager approval required
   - Over 60 days: case-by-case, VP approval required
3. If eligible, process refund and confirm timeline (5–10 business days)
4. If not eligible, explain the policy and offer alternatives (credit, plan change)

### Account Access Issues

1. Verify customer identity (email, last 4 of payment method, account ID)
2. Check for:
   - Locked account (too many failed attempts) → unlock and force password reset
   - SSO misconfiguration → verify IdP settings
   - MFA issues → generate backup codes or temporarily disable MFA
   - Expired subscription → guide through renewal
3. Walk through resolution step by step
4. Recommend enabling backup authentication methods

## Response Tone Guidelines

### Do's
- Start with empathy: "I understand how frustrating this must be"
- Use the customer's name
- Be specific about next steps and timelines
- Own the problem: "I'll personally make sure this gets resolved"
- End with a clear action item

### Don'ts
- Never blame the customer
- Never say "that's not my department" — own it and route internally
- Avoid jargon — explain technical concepts simply
- Don't make promises you can't keep on timelines
- Never share internal discussions or blame other teams

### Response Structure
1. **Acknowledge** — show you understand the issue
2. **Inform** — explain what happened or what you found
3. **Action** — state exactly what you'll do next
4. **Timeline** — give a specific timeframe for follow-up

### Example Templates

**Billing Dispute — Confirmed Overcharge:**
> Hi [Name], thank you for bringing this to our attention. I've reviewed your account and confirmed that you were incorrectly charged [amount] on [date]. I've issued a credit that will appear on your next statement. I'm sorry for the inconvenience, and I've flagged this with our billing team to prevent it from happening again. Is there anything else I can help with?

**Outage — Known Incident:**
> Hi [Name], I understand the impact this is having on your operations, and I'm sorry for the disruption. We're currently experiencing a known incident affecting [service] in [region]. Our engineering team is actively working on it, and the current ETA for resolution is [time]. You can track live updates at [status page link]. I'll also follow up personally once the issue is resolved.

**Feature Request — Not on Roadmap:**
> Hi [Name], thanks for this suggestion — it's a great idea! I've documented your request with the details you shared and submitted it to our product team. They review feature requests quarterly, so while I can't guarantee a timeline, your input directly influences our roadmap. I'll let you know if there are any updates. In the meantime, here's a workaround that might help: [workaround].

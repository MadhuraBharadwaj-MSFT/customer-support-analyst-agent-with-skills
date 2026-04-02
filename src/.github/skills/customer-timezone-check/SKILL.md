---
name: customer-timezone-check
description: Checks the current time in a customer's timezone and determines if it falls within standard business hours (9 AM – 6 PM local). Use when a support agent wants to know if it's a good time to call or schedule a follow-up with a customer based on their location or timezone.
compatibility: Requires the time-server MCP server (configured in .vscode/mcp.json) which provides the get_current_time tool.
metadata:
  author: madhura
  version: "0.1"
---

# Customer Timezone & Business Hours Check

Use this skill to determine if a customer is currently within business hours based on their timezone.

## When To Use

- User asks "Is it a good time to call [customer]?"
- User wants to schedule a follow-up and needs to know the customer's local time
- User mentions a customer's location/region and asks about availability
- User asks about business hours in a specific timezone or country

## Step-by-step Instructions

1. **Determine the customer's timezone**: Based on the customer name, location, or region mentioned by the user, map it to an IANA timezone. Use these common mappings:
   - US East Coast → `America/New_York`
   - US West Coast → `America/Los_Angeles`
   - US Central → `America/Chicago`
   - UK → `Europe/London`
   - Central Europe → `Europe/Berlin`
   - India → `Asia/Kolkata`
   - Japan → `Asia/Tokyo`
   - Australia East → `Australia/Sydney`
   - Singapore / SEA → `Asia/Singapore`

2. **Call the `get_current_time` tool** with the IANA timezone string.

3. **Evaluate business hours**: Standard business hours are **9:00 AM – 6:00 PM local time**, Monday through Friday.
   - Parse the time from the tool response
   - Check if the current day is a weekday
   - Check if the time falls within 9 AM – 6 PM

4. **Present the result** clearly:
   - State the customer's current local time
   - State whether it's within business hours (✅) or outside (❌)
   - If outside hours, suggest when business hours resume
   - If it's a weekend, note that and suggest Monday

## Guidelines

- Always use the `get_current_time` MCP tool — do not guess the time
- If the customer's timezone is ambiguous, ask the user to clarify
- Consider that some customers may have non-standard hours; note this as a caveat
- Be helpful about suggesting optimal call windows when it's currently outside hours

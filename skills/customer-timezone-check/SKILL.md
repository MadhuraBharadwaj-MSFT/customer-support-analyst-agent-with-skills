---
name: customer-timezone-check
description: Checks the current time in a customer's timezone and determines if it falls within standard business hours (9 AM - 6 PM local). Use when an agent wants to know if it's a good time to call a customer.
compatibility: Requires the time-server MCP server providing the get_current_time tool.
metadata:
  author: madhura
  version: "0.1"
---

# Customer Timezone & Business Hours Check

Check customer availability by getting their current local time via the `get_current_time` MCP tool and evaluating against standard business hours (9 AM – 6 PM, Monday–Friday).

## Usage

1. Map customer location to IANA timezone
2. Call `get_current_time` with the timezone
3. Report if within business hours or suggest when to call

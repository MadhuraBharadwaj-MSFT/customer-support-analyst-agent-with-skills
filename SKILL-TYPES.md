# Skills in Cloud-Hosted Agents

This document describes the three types of skills demonstrated in this project and how they work when hosted on Azure Functions.

## What Is a Skill?

A skill is a `SKILL.md` file that gives an agent domain-specific knowledge and step-by-step instructions for a particular task. Skills live in `.github/skills/<skill-name>/SKILL.md` and are automatically discovered by the runtime.

Skills are **not code** — they are structured markdown. They describe *what* to do, *when* to activate, and *how* to present results. The agent (defined in `AGENTS.md`) interprets and executes the skill's instructions at runtime.

### Why Skills Need a Lightweight Agent Wrapper

A skill on its own is just a knowledge file — it cannot execute anything. To host a skill as a standalone cloud service (e.g., its own Function App), it must be wrapped in a **lightweight agent** (`AGENTS.md`) that can:

1. **Interpret** the skill's instructions
2. **Execute** any tools or MCP calls the skill references
3. **Format** the results according to the skill's guidelines

This is why each skill in the `skills/` directory includes both a `SKILL.md` and an `AGENTS.md`. The agent is the thin execution layer that brings the skill to life. Without it, the skill is just documentation.

```
skills/
├── customer-feedback-sentiment/
│   ├── SKILL.md           # The skill definition (knowledge + instructions)
│   ├── AGENTS.md          # Lightweight agent wrapper (interprets + executes)
│   ├── tools/             # Python tool(s) the skill depends on
│   └── requirements.txt
├── customer-timezone-check/
│   ├── SKILL.md
│   └── AGENTS.md
└── support-procedures/
    ├── SKILL.md
    └── AGENTS.md
```

---

## Option 1: Skills with Procedural Knowledge

**Example:** `support-procedures`

This is the simplest type of skill — pure markdown, no tools, no external calls. The skill contains structured reference material that the agent uses directly in its responses.

### How It Works

```
User: "What's the escalation path for a P1 outage?"
  ↓
Agent loads support-procedures skill
  ↓
Agent reads escalation matrix, SLAs, and procedures from SKILL.md
  ↓
Agent responds using the skill content verbatim
```

### What the Skill Contains

The `SKILL.md` is a self-contained knowledge base with:

- **Escalation matrix** — P1 through P4 with response/resolution SLAs and escalation paths
- **Classification rules** — Keywords that map to each priority level
- **Step-by-step procedures** — How to handle billing disputes, outage reports, feature requests, refunds, and account access issues
- **Tone guidelines** — Do's, don'ts, and response structure (Acknowledge → Inform → Action → Timeline)
- **Response templates** — Ready-to-use templates for common scenarios

### Key Characteristics

| Aspect | Detail |
|--------|--------|
| **Dependencies** | None — pure markdown |
| **Tool calls** | None |
| **MCP servers** | None |
| **Execution model** | Agent reads and applies content directly |
| **Best for** | Policies, procedures, reference material, templates, guidelines |

### When to Use This Pattern

- The knowledge is relatively static and doesn't need real-time data
- The agent needs to follow precise procedures or templates
- You want to centralize operational knowledge in one place
- No computation or external lookups are required

---

## Option 2: Skills Using a Local Tool

**Example:** `customer-feedback-sentiment`

This skill pairs instructions with a **Python tool** that runs server-side. The skill tells the agent *what* to do, and the tool does the actual computation.

### How It Works

```
User: "Analyze this CSV of customer feedback"
  ↓
Agent loads customer-feedback-sentiment skill
  ↓
Skill instructions say: identify the feedback column, call analyze_feedback tool
  ↓
Agent calls analyze_feedback tool (Python function on the server)
  ↓
Tool processes CSV → keyword-based sentiment scoring → returns JSON
  ↓
Agent formats results per skill's presentation guidelines
```

### Skill + Tool Relationship

The **skill** (`SKILL.md`) defines:
- When to activate (user provides CSV feedback data)
- How to identify the right column
- How to present results (distribution table, themes, quotes, recommendations)

The **tool** (`tools/analyze_feedback.py`) provides:
- A Pydantic model defining expected parameters (`csv_content`, `feedback_column`)
- The actual computation (CSV parsing, sentiment scoring, theme extraction)
- Structured JSON output

```python
# tools/analyze_feedback.py
class AnalyzeFeedbackParams(BaseModel):
    csv_content: str = Field(description="The full CSV content as a string")
    feedback_column: str = Field(description="Column containing feedback text")

async def analyze_feedback(params: AnalyzeFeedbackParams) -> str:
    """Analyze customer feedback sentiment from CSV data."""
    # ... keyword-based sentiment classification
```

### Key Characteristics

| Aspect | Detail |
|--------|--------|
| **Dependencies** | Python tool in `tools/`, listed in `requirements.txt` |
| **Tool calls** | `analyze_feedback` — runs server-side in the Functions runtime |
| **MCP servers** | None |
| **Execution model** | Skill instructs → agent calls tool → tool computes → agent formats |
| **Best for** | Data processing, computation, parsing, classification, anything requiring code |

### When to Use This Pattern

- The task requires actual computation (not just knowledge lookup)
- You need deterministic, repeatable processing (e.g., CSV parsing, scoring)
- The logic is too complex for the LLM to do reliably on its own
- You want to keep the LLM focused on interpretation and presentation while code handles the data work

---

## Option 3: Hybrid — Skills That Reference MCP Tools

**Example:** `customer-timezone-check`

This skill combines procedural instructions with an **MCP server tool call**. The skill defines the workflow and business logic (timezone mapping, business hours rules), while the MCP server provides real-time data (current time in a timezone).

### How It Works

```
User: "Is it a good time to call Iris Chen? She's in Singapore."
  ↓
Agent loads customer-timezone-check skill
  ↓
Skill instructions say: map "Singapore" → Asia/Singapore, call get_current_time
  ↓
Agent calls get_current_time MCP tool (served by local time_server.py)
  ↓
MCP server returns: "Thursday, April 02, 2026 — 04:15 AM, UTC+08:00"
  ↓
Skill instructions say: compare against 9 AM–6 PM Mon–Fri
  ↓
Agent responds: "❌ It's 4:15 AM in Singapore — outside business hours. Try after 9 AM SGT."
```

### Skill + MCP Server Relationship

The **skill** (`SKILL.md`) defines:
- Location-to-timezone mapping (e.g., Singapore → `Asia/Singapore`)
- Business hours rules (9 AM – 6 PM, Monday–Friday)
- How to present the result (current time, in/out of hours, next available window)

The **MCP server** (`mcp_servers/time_server.py`) provides:
- A `get_current_time` tool that accepts an IANA timezone string
- Returns formatted current date, time, day of week, and UTC offset

The **MCP config** (`.vscode/mcp.json`) wires it together:
```json
{
  "servers": {
    "time-server": {
      "type": "local",
      "command": "python",
      "args": ["mcp_servers/time_server.py"],
      "tools": ["get_current_time"]
    }
  }
}
```

This example uses a **local** MCP server (a Python script running as a stdio subprocess), but the same pattern works with **remote** MCP servers — just change the config to use `"type": "http"` with a URL:

```json
{
  "servers": {
    "remote-time-server": {
      "type": "http",
      "url": "https://my-time-api.example.com/mcp"
    }
  }
}
```

The skill doesn't need to change at all — it just references the tool name (`get_current_time`), and the MCP config determines whether it's served locally or remotely.

### Key Characteristics

| Aspect | Detail |
|--------|--------|
| **Dependencies** | MCP server (local or remote), configured in `.vscode/mcp.json` |
| **Tool calls** | `get_current_time` — served by MCP server |
| **MCP servers** | `time-server` (local stdio, could be remote HTTP/SSE) |
| **Execution model** | Skill instructs → agent calls MCP tool → skill applies business logic → agent formats |
| **Best for** | Real-time data, external APIs, services that already expose MCP endpoints |

### When to Use This Pattern

- The skill needs real-time or external data (time, weather, stock prices, API lookups)
- You're integrating with a service that already has an MCP server
- The skill needs to combine dynamic MCP data with static business logic (e.g., "get the time" + "apply our business hours rules")
- You want to swap between local and remote implementations without changing the skill

---

## Comparison

| | Knowledge Skill | Tool Skill | MCP Hybrid Skill |
|---|---|---|---|
| **Example** | support-procedures | customer-feedback-sentiment | customer-timezone-check |
| **SKILL.md** | Contains the answer | Contains instructions for the tool | Contains instructions + business logic |
| **Tools** | None | Python function in `tools/` | MCP server tool |
| **External deps** | None | `requirements.txt` | `.vscode/mcp.json` |
| **Agent wrapper** | Reads and applies | Calls tool, formats output | Calls MCP tool, applies rules, formats |
| **Data source** | Static (in the markdown) | User-provided (e.g., CSV) | Real-time (MCP server) |
| **Update model** | Edit SKILL.md | Edit Python code | Edit SKILL.md (logic) or MCP server (data) |

## How They Work Together

In this project, a single agent (`AGENTS.md`) orchestrates all three skill types. The agent decides which skill to load based on the user's question, then follows that skill's instructions — whether that means reading markdown, calling a Python tool, or invoking an MCP server.

```
"Analyze this feedback CSV"          → customer-feedback-sentiment (tool)
"What's the escalation for a P1?"    → support-procedures (knowledge)
"Is it a good time to call Iris?"    → customer-timezone-check (MCP)
```

This demonstrates that the skill format is flexible enough to handle very different execution patterns — from zero-dependency knowledge lookups to real-time MCP integrations — all using the same `SKILL.md` contract.

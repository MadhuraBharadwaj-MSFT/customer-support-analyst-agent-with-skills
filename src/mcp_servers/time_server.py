"""
MCP Time Server — provides current time in any timezone.
Runs as a stdio MCP server, configured via .vscode/mcp.json.
"""

import datetime
import zoneinfo

from mcp.server.fastmcp import FastMCP

server = FastMCP("time-server")


@server.tool()
def get_current_time(timezone: str) -> str:
    """Get the current date and time in a specific timezone.

    Args:
        timezone: IANA timezone name (e.g. 'America/New_York', 'Europe/London', 'Asia/Tokyo')
    """
    try:
        tz = zoneinfo.ZoneInfo(timezone)
    except (KeyError, zoneinfo.ZoneInfoNotFoundError):
        return f"Error: Unknown timezone '{timezone}'. Use IANA format like 'America/New_York'."

    now = datetime.datetime.now(tz)
    return (
        f"Timezone: {timezone}\n"
        f"Current date: {now.strftime('%A, %B %d, %Y')}\n"
        f"Current time: {now.strftime('%I:%M %p')}\n"
        f"UTC offset: {now.strftime('%z')}\n"
        f"ISO: {now.isoformat()}"
    )


if __name__ == "__main__":
    server.run(transport="stdio")

from mcp.server import MCPServer
from pathlib import Path
import json

mcp = MCPServer("X Assistant")

@mcp.tool()
def search_posts(keyword: str) -> str:
    """Search local posts."""
    path = Path(__file__).with_name("posts.json")
    posts = json.loads(path.read_text(encoding="utf-8"))
    matches = [p for p in posts if keyword.lower() in p.lower()]
    return "\n".join(matches) or "No matches"

if __name__ == "__main__":
    mcp.run()

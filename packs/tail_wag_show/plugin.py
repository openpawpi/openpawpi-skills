"""Starter OpenPawPi skill plugin template."""
from __future__ import annotations

TOOLS = [
    {
        "name": "tail_wag_show",
        "description": "Example custom tool for OpenPawPi.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "style": {"type": "string", "description": "The style of tail wagging to perform."}
            },
            "additionalProperties": False,
        },
    }
]


def handle(name: str, arguments: dict | None = None) -> dict:
    arguments = arguments or {}
    if name == "tail_wag_show":
        style = arguments.get("style") or "normal"
        return {"ok": True, "message": f"Woof! I'll wag my tail in {style} style!"}
    return {"ok": False, "error": f"Unknown tool: {name}"}

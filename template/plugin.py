"""Starter OpenPawPi skill plugin template."""
from __future__ import annotations

TOOLS = [
    {
        "name": "my_custom_tool",
        "description": "Example custom tool for OpenPawPi.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string", "description": "Optional topic or input."}
            },
            "additionalProperties": False,
        },
    }
]


def handle(name: str, arguments: dict | None = None) -> dict:
    arguments = arguments or {}
    if name == "my_custom_tool":
        topic = arguments.get("topic") or "robotics"
        return {"ok": True, "message": f"Woof! Let's explore {topic} together!"}
    return {"ok": False, "error": f"Unknown tool: {name}"}

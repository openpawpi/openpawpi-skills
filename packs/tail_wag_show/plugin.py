"""OpenPawPi skill plugin: Tail Wag Show."""
from __future__ import annotations

MAX_STYLE_LEN = 40

TOOLS = [
    {
        "name": "tail_wag_show",
        "description": "Show off OpenPawPi's tail wagging in a requested style.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "style": {
                    "type": "string",
                    "maxLength": MAX_STYLE_LEN,
                    "description": "The style of tail wagging to perform (e.g. normal, excited, helicopter).",
                }
            },
            "additionalProperties": False,
        },
    }
]


def handle(name: str, arguments: dict | None = None) -> dict:
    if arguments is None:
        arguments = {}
    if not isinstance(arguments, dict):
        return {"ok": False, "error": "Invalid arguments: must be an object"}
    if name == "tail_wag_show":
        raw_style = arguments.get("style")
        if raw_style is None:
            style = "normal"
        elif not isinstance(raw_style, str):
            return {"ok": False, "error": "Invalid style: must be a string"}
        else:
            style = raw_style.strip() or "normal"
            if len(style) > MAX_STYLE_LEN:
                return {"ok": False, "error": f"Invalid style: max length is {MAX_STYLE_LEN}"}
        return {"ok": True, "style": style, "message": f"Woof! I'll wag my tail in {style} style!"}
    return {"ok": False, "error": f"Unknown tool: {name}"}

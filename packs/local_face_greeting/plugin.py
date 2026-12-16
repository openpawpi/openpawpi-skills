"""Local Face Recognition Greeting skill for OpenPawPi."""
from __future__ import annotations

TOOLS = [
    {
        "name": "greet_recognized_person",
        "description": "Format a friendly spoken greeting for a locally recognized person.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Recognized person's name (or empty if unknown)."},
                "confidence": {"type": "number", "description": "Optional match cosine score (0.0-1.0)."},
            },
            "additionalProperties": False,
        },
    }
]


def handle(name: str, arguments: dict | None = None) -> dict:
    arguments = arguments or {}
    if name != "greet_recognized_person":
        return {"ok": False, "error": f"Unknown tool: {name}"}
    person = (arguments.get("name") or "").strip()
    if person:
        return {"ok": True, "reply": f"Woof! I'm so happy to see you, {person}!"}
    return {"ok": True, "reply": "Hmm, lean a little closer so I can see your face!"}

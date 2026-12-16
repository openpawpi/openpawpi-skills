"""Open-Meteo live weather skill (zero API key required)."""
from __future__ import annotations

import json
import urllib.parse
import urllib.request

TOOLS = [
    {
        "name": "get_live_weather",
        "description": "Fetch current temperature and daily high/low for a city using Open-Meteo.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name, e.g. Chicago or Tokyo."}
            },
            "required": ["city"],
            "additionalProperties": False,
        },
    }
]


def _get_json(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=6) as r:
        return json.loads(r.read().decode("utf-8"))


def handle(name: str, arguments: dict | None = None) -> dict:
    arguments = arguments or {}
    if name != "get_live_weather":
        return {"ok": False, "error": f"Unknown tool: {name}"}
    city = (arguments.get("city") or "Chicago").strip()
    geo_url = "https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode({"name": city, "count": 1})
    geo = _get_json(geo_url)
    results = geo.get("results") or []
    if not results:
        return {"ok": False, "error": f"City not found: {city}"}
    lat, lon, label = results[0]["latitude"], results[0]["longitude"], results[0]["name"]
    w_url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        "&current=temperature_2m&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
    )
    w = _get_json(w_url)
    cur = w["current"]["temperature_2m"]
    hi = w["daily"]["temperature_2m_max"][0]
    lo = w["daily"]["temperature_2m_min"][0]
    return {
        "ok": True,
        "city": label,
        "temp_c": cur,
        "high_c": hi,
        "low_c": lo,
        "reply": f"In {label}, it is currently {cur}°C, with a high of {hi}°C and a low of {lo}°C today.",
    }

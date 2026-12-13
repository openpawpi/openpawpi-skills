"""OpenPawPi Official Motion Policy Pack #2: RL Dash & Jump."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any, Dict

_POLICY_PATH = Path(__file__).resolve().parent / "policy.json"

TOOLS = [
    {
        "name": "rl_dash_jump_demo",
        "description": "Run a safe clamped rollout of the PPO-trained 8-DOF forward dash & hop policy.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "steps": {"type": "integer", "description": "Number of 25 Hz control steps to execute (1-100, default 25)."}
            },
            "additionalProperties": False,
        },
    }
]


def handle(name: str, arguments: Dict[str, Any] | None = None) -> Dict[str, Any]:
    arguments = arguments or {}
    if name != "rl_dash_jump_demo":
        return {"ok": False, "error": f"Unknown tool: {name}"}
    from sim2real.policy_runner import PolicyRunner

    steps = max(1, min(100, int(arguments.get("steps", 25))))
    runner = PolicyRunner.from_file(_POLICY_PATH)
    runner.reset()
    last_joints = []
    for i in range(steps):
        phase = 2.0 * math.pi * (i * 0.04) * 3.0
        obs = [0.0] * 16 + [0.0, 0.0, math.sin(phase), math.cos(phase)]
        out = runner.safe_step(obs)
        if not out["ok"]:
            return {"ok": False, "aborted_at_step": i, "reason": out.get("reason")}
        last_joints = out["joints"]
    return {
        "ok": True,
        "skill": "rl_dash_jump",
        "steps_executed": steps,
        "control_hz": runner.control_hz,
        "last_joints": last_joints,
        "safety_clamped": True,
    }

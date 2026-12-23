"""OpenPawPi skill plugin: Tail Wag Show (Plan A: hip-wiggle body roll motion)."""
from __future__ import annotations

import threading
import time
from typing import Any, Callable, Dict, Optional

MAX_STYLE_LEN = 40
_PRE_WAG_SETTLE_S = 0.45
_POST_HOME_SETTLE_S = 0.35
_WAG_LOCK = threading.Lock()

# Safe PuppyPi pose profiles (bounded well inside RosbridgeRobotBackend limits:
# |roll| <= 0.28 rad, |pitch| <= 0.38 rad, height in [-13, -5], run_time in [250, 2000]).
# Each pause is >= run_time / 1000 so every pose finishes before the next command or go_home().
WAG_PROFILES: Dict[str, Dict[str, Any]] = {
    "normal": {"roll": 0.14, "pitch": 0.04, "height": -10.0, "cycles": 3, "run_time": 280, "pause": 0.32},
    "excited": {"roll": 0.22, "pitch": 0.08, "height": -10.2, "cycles": 5, "run_time": 250, "pause": 0.28},
    "helicopter": {"roll": 0.24, "pitch": 0.12, "height": -9.5, "cycles": 6, "run_time": 250, "pause": 0.28},
    "gentle": {"roll": 0.09, "pitch": -0.02, "height": -10.0, "cycles": 2, "run_time": 340, "pause": 0.38},
}

TOOLS = [
    {
        "name": "tail_wag_show",
        "description": (
            "Perform a physical hip-wiggle tail-wagging motion on OpenPawPi. "
            "Supported styles: normal, excited, helicopter, gentle (other strings fall back to normal)."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "style": {
                    "type": "string",
                    "maxLength": MAX_STYLE_LEN,
                    "description": (
                        "Tail-wagging style: normal, excited, helicopter, or gentle "
                        "(optional; unknown styles fall back to normal)."
                    ),
                }
            },
            "additionalProperties": False,
        },
    }
]


def _get_rosbridge_backend() -> Any:
    from mcp_server.backends.rosbridge_backend import RosbridgeRobotBackend

    return RosbridgeRobotBackend()


def _close_backend(backend: Any) -> None:
    """Close any underlying socket held by a transient RosbridgeRobotBackend."""
    if backend is None:
        return
    if hasattr(backend, "close") and callable(backend.close):
        try:
            backend.close()
            return
        except Exception:
            pass
    sock = getattr(backend, "_sock", None)
    if sock is not None:
        try:
            sock.close()
        except Exception:
            pass
        try:
            backend._sock = None
        except Exception:
            pass


def _perform_tail_wag(
    style: str,
    backend: Any = None,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> Dict[str, Any]:
    """Drive alternating left/right body roll poses to wag the rear-mounted tail, then re-center."""
    norm_style = (style or "").strip().lower()
    profile_key = norm_style if norm_style in WAG_PROFILES else "normal"
    profile = WAG_PROFILES[profile_key]

    if not _WAG_LOCK.acquire(blocking=False):
        return {"executed": False, "profile": profile_key, "reason": "busy"}

    owns_backend = backend is None
    steps_sent = 0
    needs_recenter = False
    result: Dict[str, Any] = {"executed": False, "profile": profile_key, "steps_sent": 0}
    try:
        if owns_backend:
            try:
                backend = _get_rosbridge_backend()
            except Exception as exc:
                result = {"executed": False, "profile": profile_key, "reason": f"backend_unavailable: {exc}"}
                return result

        # Start from a level, balanced stand before tilting.
        home_init = backend.go_home()
        if isinstance(home_init, dict) and not home_init.get("success", True):
            result = {"executed": False, "profile": profile_key, "steps_sent": 0, "reason": "go_home_failed"}
            return result
        sleep_fn(_PRE_WAG_SETTLE_S)

        for _ in range(profile["cycles"]):
            for sign in (1.0, -1.0):
                needs_recenter = True
                res = backend.set_pose(
                    roll=sign * profile["roll"],
                    pitch=profile["pitch"],
                    yaw=0.0,
                    height=profile["height"],
                    x_shift=0.5,
                    run_time=profile["run_time"],
                )
                if isinstance(res, dict) and not res.get("success", True):
                    result = {
                        "executed": False,
                        "profile": profile_key,
                        "steps_sent": steps_sent,
                        "reason": "set_pose_failed",
                    }
                    return result
                steps_sent += 1
                sleep_fn(profile["pause"])
        result = {
            "executed": True,
            "profile": profile_key,
            "cycles": profile["cycles"],
            "steps_sent": steps_sent,
        }
    except Exception as exc:
        result = {
            "executed": False,
            "profile": profile_key,
            "steps_sent": steps_sent,
            "reason": str(exc),
        }
    finally:
        if needs_recenter and backend is not None:
            recenter_err: Optional[str] = None
            try:
                home_end = backend.go_home()
                if isinstance(home_end, dict) and not home_end.get("success", True):
                    recenter_err = "recenter_go_home_failed"
                else:
                    sleep_fn(_POST_HOME_SETTLE_S)
            except Exception as exc:
                recenter_err = f"recenter_go_home_error: {exc}"
            if recenter_err is not None and result.get("executed"):
                result = {
                    "executed": False,
                    "profile": profile_key,
                    "cycles": profile["cycles"],
                    "steps_sent": steps_sent,
                    "reason": recenter_err,
                }
        if owns_backend:
            _close_backend(backend)
        _WAG_LOCK.release()
    return result


def handle(name: str, arguments: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    if arguments is None:
        arguments = {}
    if not isinstance(arguments, dict):
        return {"ok": False, "error": "Invalid arguments: must be an object"}
    if name == "tail_wag_show":
        extra = set(arguments.keys()) - {"style"}
        if extra:
            return {"ok": False, "error": f"Unexpected arguments: {sorted(extra)}"}
        raw_style = arguments.get("style")
        if raw_style is None:
            style = "normal"
        elif not isinstance(raw_style, str):
            return {"ok": False, "error": "Invalid style: must be a string"}
        else:
            style = raw_style.strip() or "normal"
            if len(style) > MAX_STYLE_LEN:
                return {"ok": False, "error": f"Invalid style: max length is {MAX_STYLE_LEN}"}
        motion = _perform_tail_wag(style)
        return {
            "ok": True,
            "style": style,
            "motion": motion,
            "message": f"Woof! I'll wag my tail in {style} style!",
        }
    return {"ok": False, "error": f"Unknown tool: {name}"}

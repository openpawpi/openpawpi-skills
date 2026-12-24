"""Unit tests for the tail_wag_show skill pack in openpawpi-skills."""
from __future__ import annotations

import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SKILLS_REPO = Path(__file__).resolve().parents[1]
PACK_DIR = SKILLS_REPO / "packs" / "tail_wag_show"
OPENPAWPI_REPO = SKILLS_REPO.parent / "openpawpi"


def _load_plugin_module():
    spec = importlib.util.spec_from_file_location("tail_wag_show_plugin", PACK_DIR / "plugin.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _FakeSock:
    def __init__(self):
        self.closed = False

    def close(self):
        self.closed = True


class _FakeBackend:
    def __init__(
        self,
        fail_on_step: int | None = None,
        return_false_on_step: int | None = None,
        home_ok: bool = True,
        final_home_ok: bool = True,
        final_home_raises: bool = False,
    ):
        self.poses = []
        self.home_calls = 0
        self.fail_on_step = fail_on_step
        self.return_false_on_step = return_false_on_step
        self.home_ok = home_ok
        self.final_home_ok = final_home_ok
        self.final_home_raises = final_home_raises
        self._sock = _FakeSock()

    def set_pose(self, **kwargs):
        if self.fail_on_step is not None and len(self.poses) == self.fail_on_step:
            raise RuntimeError("servo bus error")
        if self.return_false_on_step is not None and len(self.poses) == self.return_false_on_step:
            return {"success": False, "backend": "rosbridge"}
        self.poses.append(kwargs)
        return {"success": True}

    def go_home(self):
        self.home_calls += 1
        if self.home_calls == 1:
            return {"success": self.home_ok}
        if self.final_home_raises:
            raise RuntimeError("final home error")
        return {"success": self.final_home_ok}


class TestTailWagShowSkill(unittest.TestCase):
    def test_pack_files_entrypoints_skill_md_and_registry(self):
        manifest_path = PACK_DIR / "skill.json"
        self.assertTrue(manifest_path.is_file())
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema_version"], 1)
        self.assertEqual(manifest["id"], "tail_wag_show")
        self.assertEqual(manifest["version"], "1.1.0")
        self.assertIn("voice", manifest["permissions"])
        self.assertIn("motion", manifest["permissions"])

        entrypoints = manifest["entrypoints"]
        prompt_path = PACK_DIR / entrypoints["prompt"]
        plugin_path = PACK_DIR / entrypoints["plugin"]
        self.assertTrue(prompt_path.is_file())
        self.assertTrue(plugin_path.is_file())

        skill_md = prompt_path.read_text(encoding="utf-8")
        self.assertIn('"wag tail"', skill_md)
        self.assertIn('"show your tail"', skill_md)
        self.assertIn("tail_wag_show(style=...)", skill_md)
        self.assertEqual(skill_md.count('"') % 2, 0)

        registry = json.loads((SKILLS_REPO / "registry.json").read_text(encoding="utf-8"))
        entries = [s for s in registry["skills"] if s["id"] == "tail_wag_show"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["version"], manifest["version"])
        self.assertIn("motion", entries[0]["permissions"])

    def test_perform_tail_wag_motion_profiles_settle_and_recovery(self):
        plugin = _load_plugin_module()

        for style, expected_profile, expected_cycles in (
            ("normal", "normal", 3),
            ("  excited  ", "excited", 4),
            ("helicopter", "helicopter", 6),
            ("gentle", "gentle", 2),
            ("custom_fun", "normal", 3),
        ):
            fb = _FakeBackend()
            sleeps = []
            res = plugin._perform_tail_wag(style, backend=fb, sleep_fn=sleeps.append)
            self.assertTrue(res["executed"])
            self.assertEqual(res["profile"], expected_profile)
            self.assertEqual(res["cycles"], expected_cycles)
            self.assertEqual(len(fb.poses), expected_cycles * 2)
            # Pre-wag go_home + post-wag go_home
            self.assertEqual(fb.home_calls, 2)
            # Pre-settle + one pause per pose (>= run_time/1000) + post-home settle
            self.assertEqual(len(sleeps), expected_cycles * 2 + 2)
            for idx, pose in enumerate(fb.poses):
                self.assertLessEqual(abs(pose["roll"]), 0.20)
                self.assertGreaterEqual(pose["run_time"], 275)
                self.assertGreaterEqual(pose["height"], -9.2)
                self.assertLessEqual(pose["height"], -8.0)
                self.assertEqual(pose["x_shift"], 0.8)
                self.assertEqual(pose["yaw"], 0.0)
                self.assertGreaterEqual(sleeps[idx + 1], pose["run_time"] / 1000.0)
                if idx % 2 == 0:
                    self.assertGreater(pose["roll"], 0)
                else:
                    self.assertLess(pose["roll"], 0)
            # Smooth ramp-in on first step and ramp-out on last step
            self.assertLess(abs(fb.poses[0]["roll"]), abs(fb.poses[1]["roll"]))
            self.assertLess(abs(fb.poses[-1]["roll"]), abs(fb.poses[-2]["roll"]))

        # set_pose returning {"success": False} must be treated as failure and still go_home()
        fb_false = _FakeBackend(return_false_on_step=1)
        false_res = plugin._perform_tail_wag("normal", backend=fb_false, sleep_fn=lambda _: None)
        self.assertFalse(false_res["executed"])
        self.assertEqual(false_res["reason"], "set_pose_failed")
        self.assertEqual(fb_false.home_calls, 2)

        # Exception mid-wag must still call go_home() in finally
        fb_err = _FakeBackend(fail_on_step=2)
        err_res = plugin._perform_tail_wag("excited", backend=fb_err, sleep_fn=lambda _: None)
        self.assertFalse(err_res["executed"])
        self.assertIn("servo bus error", err_res["reason"])
        self.assertEqual(fb_err.home_calls, 2)

        # Owned backend socket must be closed in finally
        fb_owned = _FakeBackend()
        sock_ref = fb_owned._sock
        with mock.patch.object(plugin, "_get_rosbridge_backend", return_value=fb_owned):
            owned_res = plugin._perform_tail_wag("gentle", sleep_fn=lambda _: None)
            self.assertTrue(owned_res["executed"])
            self.assertTrue(sock_ref.closed)
            self.assertIsNone(fb_owned._sock)

        # Failed initial go_home() must abort without retrying go_home() in finally
        fb_home_fail = _FakeBackend(home_ok=False)
        hf_res = plugin._perform_tail_wag("normal", backend=fb_home_fail, sleep_fn=lambda _: None)
        self.assertFalse(hf_res["executed"])
        self.assertEqual(hf_res["reason"], "go_home_failed")
        self.assertEqual(fb_home_fail.home_calls, 1)
        self.assertEqual(len(fb_home_fail.poses), 0)

        # Final recovery go_home() returning False or raising must NOT report executed=True
        fb_recenter_false = _FakeBackend(final_home_ok=False)
        rf_res = plugin._perform_tail_wag("gentle", backend=fb_recenter_false, sleep_fn=lambda _: None)
        self.assertFalse(rf_res["executed"])
        self.assertEqual(rf_res["reason"], "recenter_go_home_failed")
        self.assertEqual(fb_recenter_false.home_calls, 2)

        fb_recenter_err = _FakeBackend(final_home_raises=True)
        re_res = plugin._perform_tail_wag("gentle", backend=fb_recenter_err, sleep_fn=lambda _: None)
        self.assertFalse(re_res["executed"])
        self.assertIn("final home error", re_res["reason"])
        self.assertEqual(fb_recenter_err.home_calls, 2)

        # Concurrent call while lock is held returns busy immediately
        with plugin._WAG_LOCK:
            busy_res = plugin._perform_tail_wag("normal", backend=_FakeBackend(), sleep_fn=lambda _: None)
            self.assertFalse(busy_res["executed"])
            self.assertEqual(busy_res["reason"], "busy")

        # Graceful fallback when rosbridge backend is unavailable
        with mock.patch.object(plugin, "_get_rosbridge_backend", side_effect=OSError("no rosbridge")):
            off_res = plugin._perform_tail_wag("normal", sleep_fn=lambda _: None)
            self.assertFalse(off_res["executed"])
            self.assertIn("backend_unavailable", off_res["reason"])

    def test_handle_valid_and_invalid_inputs(self):
        plugin = _load_plugin_module()
        self.assertEqual([t["name"] for t in plugin.TOOLS], ["tail_wag_show"])

        with mock.patch.object(plugin, "_perform_tail_wag", return_value={"executed": True, "profile": "normal"}) as wag:
            default_res = plugin.handle("tail_wag_show", {})
            self.assertTrue(default_res["ok"])
            self.assertEqual(default_res["style"], "normal")
            self.assertTrue(default_res["motion"]["executed"])
            wag.assert_called_with("normal")

            blank_res = plugin.handle("tail_wag_show", {"style": "   "})
            self.assertTrue(blank_res["ok"])
            self.assertEqual(blank_res["style"], "normal")

            custom_res = plugin.handle("tail_wag_show", {"style": "  helicopter  "})
            self.assertTrue(custom_res["ok"])
            self.assertEqual(custom_res["style"], "helicopter")
            self.assertIn("helicopter", custom_res["message"])

            unknown_style_res = plugin.handle("tail_wag_show", {"style": "party"})
            self.assertTrue(unknown_style_res["ok"])
            self.assertEqual(unknown_style_res["style"], "party")

        self.assertFalse(plugin.handle("tail_wag_show", {"style": "normal", "extra": 1})["ok"])
        self.assertFalse(plugin.handle("tail_wag_show", {"style": 123})["ok"])
        self.assertFalse(plugin.handle("tail_wag_show", {"style": "x" * (plugin.MAX_STYLE_LEN + 1)})["ok"])
        self.assertFalse(plugin.handle("tail_wag_show", "not-a-dict")["ok"])  # type: ignore[arg-type]
        self.assertFalse(plugin.handle("other_tool", {})["ok"])

    def test_loads_in_openpawpi_skill_manager(self):
        if not OPENPAWPI_REPO.is_dir():
            self.skipTest("Sibling openpawpi repo not found")
        if str(OPENPAWPI_REPO) not in sys.path:
            sys.path.insert(0, str(OPENPAWPI_REPO))
        from skills_loader.loader import SkillPluginManager
        from skills_loader.manifest import validate_manifest

        manifest = json.loads((PACK_DIR / "skill.json").read_text(encoding="utf-8"))
        validated = validate_manifest(manifest, PACK_DIR)
        self.assertEqual(validated["id"], "tail_wag_show")

        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            shutil.copytree(PACK_DIR, ws / "skills" / "tail_wag_show")
            mgr = SkillPluginManager(ws)
            mgr.reload()
            self.assertTrue(mgr.has_tool("tail_wag_show"))

            res = mgr.call_tool("tail_wag_show", {"style": "excited"})
            self.assertTrue(res["ok"])
            self.assertIn("excited", res["message"])
            self.assertIn("motion", res)

            bad = mgr.call_tool("tail_wag_show", {"style": ["invalid"]})
            self.assertFalse(bad["ok"])


if __name__ == "__main__":
    unittest.main()

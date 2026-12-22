"""Unit tests for the tail_wag_show skill pack in openpawpi-skills."""
from __future__ import annotations

import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

SKILLS_REPO = Path(__file__).resolve().parents[1]
PACK_DIR = SKILLS_REPO / "packs" / "tail_wag_show"
OPENPAWPI_REPO = SKILLS_REPO.parent / "openpawpi"


def _load_plugin_module():
    spec = importlib.util.spec_from_file_location("tail_wag_show_plugin", PACK_DIR / "plugin.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestTailWagShowSkill(unittest.TestCase):
    def test_pack_files_entrypoints_skill_md_and_registry(self):
        manifest_path = PACK_DIR / "skill.json"
        self.assertTrue(manifest_path.is_file())
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema_version"], 1)
        self.assertEqual(manifest["id"], "tail_wag_show")
        self.assertEqual(manifest["version"], "1.0.0")
        self.assertIn("voice", manifest["permissions"])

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

    def test_handle_valid_and_invalid_inputs(self):
        plugin = _load_plugin_module()
        self.assertEqual([t["name"] for t in plugin.TOOLS], ["tail_wag_show"])

        default_res = plugin.handle("tail_wag_show", {})
        self.assertTrue(default_res["ok"])
        self.assertEqual(default_res["style"], "normal")
        self.assertIn("normal", default_res["message"])

        blank_res = plugin.handle("tail_wag_show", {"style": "   "})
        self.assertTrue(blank_res["ok"])
        self.assertEqual(blank_res["style"], "normal")

        custom_res = plugin.handle("tail_wag_show", {"style": "  helicopter  "})
        self.assertTrue(custom_res["ok"])
        self.assertEqual(custom_res["style"], "helicopter")
        self.assertIn("helicopter", custom_res["message"])

        non_str = plugin.handle("tail_wag_show", {"style": 123})
        self.assertFalse(non_str["ok"])
        self.assertIn("string", non_str["error"])

        too_long = plugin.handle("tail_wag_show", {"style": "x" * (plugin.MAX_STYLE_LEN + 1)})
        self.assertFalse(too_long["ok"])
        self.assertIn("max length", too_long["error"])

        bad_args = plugin.handle("tail_wag_show", "not-a-dict")  # type: ignore[arg-type]
        self.assertFalse(bad_args["ok"])

        unknown_res = plugin.handle("other_tool", {})
        self.assertFalse(unknown_res["ok"])
        self.assertIn("Unknown tool", unknown_res["error"])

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

            bad = mgr.call_tool("tail_wag_show", {"style": ["invalid"]})
            self.assertFalse(bad["ok"])


if __name__ == "__main__":
    unittest.main()

# Changelog

## [v0.2.0] - 2026-12-13

Initial official release of the **OpenPawPi Skills & Motion Policy Registry** (aligned with `openpawpi v0.2.0`).

### Added
- **`registry.json` (Schema v1)** with automated GitHub Actions PR validator (`scripts_validate.py`).
- **Official Skill Entries**:
  - `geoguessr_area_code` (`v1.1.0`, all 346 US area codes + Easy/Medium/Hard tiers)
  - `weather_lookup` (`v1.0.0`, free live Open-Meteo global weather)
- **Official Sim-to-Real Motion Policy Pack #1 (`packs/rl_stable_trot/`)**:
  - Trained on Apple M3 Pro (45,000 PPO steps in `16.2s`, 46x forward distance gain, 160/160 steps upright).
  - Includes `< 75 KB` pure-NumPy `policy.json`, MuJoCo `preview.gif`, `training_card.md` hardware benchmark, and MCP `plugin.py`.
- **3-File Starter Template (`template/`)** + bilingual English/Chinese publishing, 3D MuJoCo viewer, and Google Colab training guides.

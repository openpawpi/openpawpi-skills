# 🧩 OpenPawPi Skills Registry

Official community skill index & starter template for **[OpenPawPi](https://github.com/kevin8864/openpawpi)** — the open-source AI robot dog framework for Raspberry Pi 5.

[中文说明](README_zh.md)

## 🚀 Install Any Community Skill

```bash
python3 -m skills_loader install https://github.com/<author>/<skill-repo>
```

Then tell your robot dog **"reload skills"** (`puppy_reload`) — zero restart required!

## 🛠️ Publish Your Own Skill in 3 Steps

1. **Create a new GitHub repo** and copy the 3 starter files from [`template/`](template/):
   - `skill.json` (manifest & permissions: `voice`, `motion`, `audio`, `memory`, `network`)
   - `SKILL.md` (instructions for the AI brain)
   - `plugin.py` (exports `TOOLS` list and `handle(name, arguments)` function)
2. **Test locally** inside OpenPawPi:
   ```bash
   python3 -m skills_loader install /path/to/your-skill-repo
   ```
3. **Open a Pull Request** adding 1 entry to [`registry.json`](registry.json). GitHub Actions automatically validates your manifest and permissions!

## 📦 Featured Official Skills

| Skill ID | Description | Permissions |
|---|---|---|
| `geoguessr_area_code` | All 346 active US area codes with Easy/Medium/Hard tiers & streaks | `voice`, `motion`, `memory` |
| `weather_lookup` | Free live global weather & daily forecast via Open-Meteo | `voice`, `network` |

## 📄 License

MIT License

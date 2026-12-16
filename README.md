# 🧩 OpenPawPi Skills & Motion Policy Registry

Official community **Skills** and **Sim-to-Real RL Motion Policy Packs** registry for **[OpenPawPi](https://github.com/openpawpi/openpawpi)** — the open-source AI robot dog framework for Raspberry Pi 5.

[中文说明](README_zh.md) | [OpenPawPi Core](https://github.com/openpawpi/openpawpi) | [Interactive Docs](https://openpawpi.com)

---

## 📦 Featured Official Skills & Motion Packs

| ID | Type | Description | Permissions |
|---|---|---|---|
| [`local_face_greeting`](packs/local_face_greeting/) | **Skill** | Local Raspberry Pi 5 face-memory greeting (OpenCV YuNet + SFace, zero cloud upload) | `voice`, `memory` |
| [`open_meteo_weather`](packs/open_meteo_weather/) | **Skill** | Live global weather via Open-Meteo (zero API key; usable from local Ollama or cloud chat) | `voice`, `network` |
| `geoguessr_area_code` | Skill | All 346 active US area codes with Easy/Medium/Hard tiers & streaks | `voice`, `motion`, `memory` |
| `weather_lookup` | Skill | Free live global weather & daily forecast via Open-Meteo (zero key) | `voice`, `network` |
| [`rl_stable_trot`](packs/rl_stable_trot/) | **Motion Policy** | PPO-trained 8-DOF forward trot (75 KB pure-NumPy Pi 5 inference + safety clamps) | `motion` |
| [`rl_dash_jump`](packs/rl_dash_jump/) | **Motion Policy** | High-speed forward sprint & hop (1.60m in 6.4s, trained in 32.9s on M3 Pro) | `motion` |
| [`rl_push_recovery`](packs/rl_push_recovery/) | **Motion Policy** | Domain-randomized balance & push-recovery under random external shoves | `motion` |

> **Note**: All packs in this registry (including the 3 MuJoCo simulation gait packs below and optional breed personality profiles) are **100% optional** — OpenPawPi Core runs cleanly without installing any extra pack.

### 🎬 Optional MuJoCo Simulation Motion Policy Previews

| #1 Stable Trot (`rl_stable_trot`) | #2 Sprint & Hop (`rl_dash_jump`) | #3 Push-Recovery (`rl_push_recovery`) |
|---|---|---|
| ![Stable Trot](packs/rl_stable_trot/preview.gif) | ![Dash Jump](packs/rl_dash_jump/preview.gif) | ![Push Recovery](packs/rl_push_recovery/preview.gif) |
| [Training Card](packs/rl_stable_trot/training_card.md) | [Training Card](packs/rl_dash_jump/training_card.md) | [Training Card](packs/rl_push_recovery/training_card.md) |

---

## 🚀 Install Any Community Skill or Motion Pack

```bash
python3 -m skills_loader install https://github.com/<author>/<skill-or-motion-repo>
```

Then tell your robot dog **"reload skills"** (`puppy_reload`) — **zero restart required!**

---

## 🧠 Train & Publish Your Own Sim-to-Real Motion Policy Pack

Anyone can train a new 8-DOF trick in MuJoCo and share a tiny `< 100 KB` `policy.json` — other makers run it on **Raspberry Pi 5 CPU with zero GPU and zero PyTorch**!

### Hardware Requirements
| Scenario | Minimum Hardware | Recommended Hardware | Typical Time |
|---|---|---|---|
| **Run Motion Pack on Robot** | Raspberry Pi 5 (CPU only, no GPU) | Raspberry Pi 5 | Real-time 25–50 Hz (`< 1 ms/step`) |
| **Train Locally + 3D Viewer** | Any 4-core Mac / Win / Linux, 8 GB RAM | Apple Silicon (M1–M4, 16 GB+) or RTX 3060+ | **16s – 3 min** (45k steps on Apple M3 Pro = `16.2s`) |
| **Zero-Setup Cloud Training** | Google Colab Free Tier | Colab Pro | 1–3 min (renders preview GIF/MP4) |

- **3D Interactive Tuning on Mac**:
  ```bash
  mjpython -m mujoco.viewer --mjcf=sim2real/models/puppypi.xml
  ```
- **One-Click Google Colab Trainer**: Open [`sim2real/OpenPawPi_Train_Motion.ipynb`](https://github.com/openpawpi/openpawpi/blob/main/sim2real/OpenPawPi_Train_Motion.ipynb) in Google Colab and click **Run all**.

---

## 🛠️ Publish to This Registry in 3 Steps

1. **Create a new GitHub repo** using [`template/`](template/) (for skills) or [`packs/rl_stable_trot/`](packs/rl_stable_trot/) (for RL motion packs):
   - Required: `skill.json` (manifest + minimal permissions), `SKILL.md`, `plugin.py`
   - For Motion Packs: also include `policy.json`, `preview.gif`, and `training_card.md`
2. **Test locally** inside OpenPawPi:
   ```bash
   python3 -m skills_loader install /path/to/your-repo
   ```
3. **Open a Pull Request** adding 1 entry to [`registry.json`](registry.json) — GitHub Actions automatically validates schema, SemVer, unique IDs, and permissions.

## 📄 License

MIT License

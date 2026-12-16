# 🧩 OpenPawPi 社区技能与 RL 动作包索引仓

**[OpenPawPi](https://github.com/openpawpi/openpawpi)** 官方社区 **技能（Skills）** 与 **Sim-to-Real 强化学习动作包（Motion Policy Packs）** 应用商店索引仓。

[English](README.md) | [OpenPawPi 核心仓](https://github.com/openpawpi/openpawpi) | [6 国语言互动文档](https://openpawpi.com)

---

## 📦 官方样板技能与 RL 动作包

| ID | 类型 | 功能说明 | 权限 |
|---|---|---|---|
| [`local_face_greeting`](packs/local_face_greeting/) | **技能包** | 树莓派 5 本地人脸记忆打招呼（OpenCV YuNet + SFace，照片不上传云端） | `voice`, `memory` |
| [`open_meteo_weather`](packs/open_meteo_weather/) | **技能包** | Open-Meteo 全球实时天气查询（免 API Key，本地 Ollama / 云端均可调用） | `voice`, `network` |
| `geoguessr_area_code` | 技能 | 全美 346 个区号猜谜（简单/中等/困难三档 + 连胜太空步） | `voice`, `motion`, `memory` |
| `weather_lookup` | 技能 | 免费 Open-Meteo 全球实时天气与今日预报（零 Key） | `voice`, `network` |
| [`rl_stable_trot`](packs/rl_stable_trot/) | **RL 动作包** | PPO 训练的 8 舵机稳态动态小跑（75 KB 纯 NumPy 推理 + 硬件安全限幅） | `motion` |
| [`rl_dash_jump`](packs/rl_dash_jump/) | **RL 动作包** | 高速向前冲刺跳跃（6.4 秒冲 1.60 米，M3 Pro 32.9 秒训成） | `motion` |
| [`rl_push_recovery`](packs/rl_push_recovery/) | **RL 动作包** | 域随机化抗推自平衡（承受随机外力推搡 160/160 步稳立不倒） | `motion` |

### 🎬 官方 Sim-to-Real RL 动作包仿真预览

| #1 稳态小跑 (`rl_stable_trot`) | #2 冲刺跳跃 (`rl_dash_jump`) | #3 被推不倒 (`rl_push_recovery`) |
|---|---|---|
| ![稳态小跑](packs/rl_stable_trot/preview.gif) | ![冲刺跳跃](packs/rl_dash_jump/preview.gif) | ![被推不倒](packs/rl_push_recovery/preview.gif) |
| [训练基准卡](packs/rl_stable_trot/training_card.md) | [训练基准卡](packs/rl_dash_jump/training_card.md) | [训练基准卡](packs/rl_push_recovery/training_card.md) |

---

## 🚀 一行命令安装任意社区技能 / 动作包

```bash
python3 -m skills_loader install https://github.com/<作者>/<技能或动作仓库>
```

装完直接对机器狗说 **「重新加载技能」**（`puppy_reload`），**零重启秒生效！**

---

## 🧠 训练并发布你自己的 Sim-to-Real 新动作

用 MuJoCo + PPO 训出一个新绝活，导出 `< 100 KB` 的 `policy.json`——**其他小朋友不需要显卡、不需要装 PyTorch，在树莓派 5 纯 CPU 上就能 50 Hz 实时跑起来！**

### 硬件配置要求
| 场景 | 最低配置 | 推荐配置 | 预计耗时 |
|---|---|---|---|
| **在机器狗上运行动作包** | 树莓派 5（纯 CPU，无需 GPU） | 树莓派 5 | 实时 25–50 Hz（`< 1 ms/步`） |
| **本地训练 + 3D 实时调教** | 任意 4 核 Mac / Win / Linux，8 GB 内存 | Apple Silicon (M1–M4, 16 GB+) 或 RTX 3060+ | **16 秒 – 3 分钟**（Apple M3 Pro 45,000 步实测 `16.2s`） |
| **零安装云端训练** | Google Colab 免费版 | Colab Pro | 1–3 分钟（自动渲染 GIF/MP4 回看） |

- **在 Mac 上打开 3D 实时交互仿真窗口（可 360° 旋转、拖拽小狗）**：
  ```bash
  mjpython -m mujoco.viewer --mjcf=sim2real/models/puppypi.xml
  ```
- **Google Colab 一键云端训练**：打开 [`sim2real/OpenPawPi_Train_Motion.ipynb`](https://github.com/openpawpi/openpawpi/blob/main/sim2real/OpenPawPi_Train_Motion.ipynb) 点击 **Run all** 即可。

---

## 🛠️ 3 步上架你的技能或动作包

1. **新建一个独立的 GitHub 小仓**，复制 [`template/`](template/)（技能模板）或 [`packs/rl_stable_trot/`](packs/rl_stable_trot/)（RL 动作包模板）：
   - 必需文件：`skill.json`、`SKILL.md`、`plugin.py`
   - RL 动作包额外包含：`policy.json`、`preview.gif`、`training_card.md`
2. **本地安装验证**：
   ```bash
   python3 -m skills_loader install /你的仓库路径
   ```
3. **提 1 行 JSON 的 Pull Request** 到 [`registry.json`](registry.json)，GitHub Actions 会自动校验格式、版本号和权限！

## 📄 开源协议

MIT License

# 🧩 OpenPawPi 社区技能与 RL 动作包索引仓

**[OpenPawPi](https://github.com/kevin8864/openpawpi)** 官方社区 **技能（Skills）** 与 **Sim-to-Real 强化学习动作包（Motion Policy Packs）** 应用商店索引仓。

[English](README.md) | [OpenPawPi 核心仓](https://github.com/kevin8864/openpawpi) | [6 国语言互动文档](https://kevin8864.github.io/openpawpi/)

---

## 📦 官方样板技能与 RL 动作包

| ID | 类型 | 功能说明 | 权限 |
|---|---|---|---|
| `geoguessr_area_code` | 技能 | 全美 346 个区号猜谜（简单/中等/困难三档 + 连胜太空步） | `voice`, `motion`, `memory` |
| `weather_lookup` | 技能 | 免费 Open-Meteo 全球实时天气与今日预报（零 Key） | `voice`, `network` |
| [`rl_stable_trot`](packs/rl_stable_trot/) | **RL 动作包** | PPO 训练的 8 舵机稳态动态小跑（75 KB 纯 NumPy 推理 + 硬件安全限幅） | `motion` |

### 🎬 官方 RL 动作包 #1 仿真预览（`rl_stable_trot`）

![RL Stable Trot MuJoCo 仿真预览](packs/rl_stable_trot/preview.gif)

完整实测基准与舵机安全限幅见 [`packs/rl_stable_trot/training_card.md`](packs/rl_stable_trot/training_card.md)。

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
- **Google Colab 一键云端训练**：打开 [`sim2real/OpenPawPi_Train_Motion.ipynb`](https://github.com/kevin8864/openpawpi/blob/main/sim2real/OpenPawPi_Train_Motion.ipynb) 点击 **Run all** 即可。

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

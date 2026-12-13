# 🧩 OpenPawPi 社区技能索引仓

**[OpenPawPi](https://github.com/kevin8864/openpawpi)** 官方社区技能“应用商店”索引仓与 3 文件技能开发模板。

[English](README.md)

## 🚀 一行命令安装社区技能

```bash
python3 -m skills_loader install https://github.com/<作者>/<技能仓库>
```

装完直接对机器狗说 **「重新加载技能」**（`puppy_reload`），**零重启秒生效！**

## 🛠️ 3 步发布你自己的小狗技能

1. **新建一个独立的 GitHub 小仓**，把 [`template/`](template/) 里的 3 个文件拷进去改一改：
   - `skill.json`（技能清单与最小权限声明：`voice`、`motion`、`audio`、`memory`、`network`）
   - `SKILL.md`（告诉小狗大脑什么时候调用这个技能）
   - `plugin.py`（导出 `TOOLS` 列表和 `handle(name, arguments)` 函数）
2. **本地安装测试**：
   ```bash
   python3 -m skills_loader install /你的技能目录路径
   ```
3. **提一个 Pull Request**，往 [`registry.json`](registry.json) 里加上 1 条记录，GitHub Actions 会自动校验格式与权限！

## 📦 官方样板技能

| 技能 ID | 功能说明 | 权限 |
|---|---|---|
| `geoguessr_area_code` | 全美 346 个区号猜谜（简单/中等/困难三档 + 连胜太空步） | `voice`, `motion`, `memory` |
| `weather_lookup` | 免费 Open-Meteo 全球实时天气与今日预报（零 Key） | `voice`, `network` |

## 📄 开源协议

MIT License

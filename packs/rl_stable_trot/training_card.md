# Training Card: `rl_stable_trot` (OpenPawPi Motion Policy Pack)

## Overview
- **Task**: `trot` locomotion for 8-DOF PuppyPi (`puppypi_8dof`)
- **Algorithm**: Proximal Policy Optimization (PPO, 2x48 Tanh MLP, `75282` bytes exported JSON)
- **Control Rate**: `25 Hz` (pure-Python/NumPy inference, `< 1 ms/step` on Raspberry Pi 5 CPU — **no PyTorch or GPU needed on the robot**)

## Reference Benchmark
- **Training Machine**: `Darwin arm64 (11 CPU threads)`
- **Timesteps**: `157,696`
- **Wall-Clock Time**: `57.6s`
- **Before Training**: reward `95.2`, distance `0.001 m`, peak height `0.141 m`, survived `160` steps
- **After Training**: reward `179.95`, distance `1.609 m`, peak height `0.16 m`, survived `160` steps

## Hardware Requirements
| Mode | Minimum Hardware | Recommended Hardware | Typical Time |
|---|---|---|---|
| **Run on Robot** | Raspberry Pi 5 (CPU only, no GPU) | Raspberry Pi 5 | Real-time 25–50 Hz |
| **Train Locally** | Any 4-core Mac / Windows / Linux laptop, 8 GB RAM | Apple Silicon (M1–M4, 16 GB+) or RTX 3060+ | 15s–3 min |
| **Cloud Training** | Google Colab (Free CPU/T4) | Colab Pro | 1–3 min |

## Safety Limits Enforced by `PolicyRunner`
- **Joint Angle Clamp**: `[-1.1, 1.1] rad`
- **Max Slew Rate**: `0.25 rad/step`
- **Emergency Abort**: Instant neutral stance recovery whenever `SafetyGuard` triggers.

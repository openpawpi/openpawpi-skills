# RL Stable Trot (Sim-to-Real Motion Pack #1)

When the user asks PawPi to show off its RL-trained trot or Sim-to-Real motion policy:
1. Call `rl_stable_trot_demo(steps=25)` to execute a safe, clamped rollout of the trained policy.
2. Share the step count and confirm that all joint angles stayed within hardware safety limits.

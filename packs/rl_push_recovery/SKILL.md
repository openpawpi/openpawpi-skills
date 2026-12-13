# RL Push-Recovery Balance (Sim-to-Real Motion Pack #3)

When the user asks PawPi to enter balance mode or demonstrate push-recovery:
1. Call `rl_push_recovery_demo(steps=25)` to execute a safe, clamped balance rollout.
2. Confirm that PuppyPi is holding steady balance within hardware safety limits.

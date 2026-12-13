# RL Dash & Jump (Sim-to-Real Motion Pack #2)

When the user asks PawPi to sprint, dash forward, or do its RL jump trick:
1. Call `rl_dash_jump_demo(steps=25)` to execute a safe, hardware-clamped sprint rollout.
2. Confirm safety clamping and report how many steps ran.

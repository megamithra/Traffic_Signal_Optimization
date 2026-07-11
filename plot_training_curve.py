import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/rewards.csv")

plt.figure(figsize=(8, 5))

plt.plot(df["reward"])

plt.title("Training Reward Curve")

plt.xlabel("Episode")

plt.ylabel("Reward")

plt.savefig("results/reward_curve.png")

print("Reward curve saved!")
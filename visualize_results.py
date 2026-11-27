
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load actual evaluation results
df = pd.read_csv("results/evaluation_results.csv")

os.makedirs("results", exist_ok=True)

methods = ["Fixed Timer", "RL Agent"]

# Average Queue Comparison
plt.figure(figsize=(8, 5))
plt.bar(methods, [
    df.loc[df["Metric"] == "Avg Queue", "Fixed_Time"].iloc[0],
    df.loc[df["Metric"] == "Avg Queue", "RL"].iloc[0]
])
plt.title("Average Queue Length Comparison")
plt.ylabel("Average Queue Length")
plt.savefig("results/queue_comparison.png")
plt.close()

# Reward Comparison
plt.figure(figsize=(8, 5))
plt.bar(methods, [
    df.loc[df["Metric"] == "Reward", "Fixed_Time"].iloc[0],
    df.loc[df["Metric"] == "Reward", "RL"].iloc[0]
])
plt.title("Average Reward Comparison")
plt.ylabel("Reward")
plt.savefig("results/reward_comparison.png")
plt.close()

print("Comparison charts generated using actual evaluation results!")

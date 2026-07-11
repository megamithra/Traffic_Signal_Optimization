import matplotlib.pyplot as plt

methods = ["Fixed Timer", "RL Agent"]

average_queue = [42, 18]

average_reward = [-4200, -1800]

# Queue Comparison

plt.figure(figsize=(8, 5))

plt.bar(methods, average_queue)

plt.title("Average Queue Length Comparison")

plt.ylabel("Average Queue Length")

plt.savefig("queue_comparison.png")

# Reward Comparison

plt.figure(figsize=(8, 5))

plt.bar(methods, average_reward)

plt.title("Average Reward Comparison")

plt.ylabel("Reward")

plt.savefig("reward_comparison.png")
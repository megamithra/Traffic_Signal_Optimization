from traffic_env import TrafficEnvironment
from q_learning_agent import QLearningAgent
import pickle
import os

env = TrafficEnvironment()

agent = QLearningAgent(
    learning_rate=0.1,
    discount_factor=0.95,
    epsilon=0.2
)

episodes = 5000

episode_rewards = []

for episode in range(episodes):

    state = env.reset()

    total_reward = 0

    for step in range(100):

        action = agent.choose_action(state)

        next_state, reward, done = env.step(action)

        agent.update(
            state,
            action,
            reward,
            next_state
        )

        state = next_state

        total_reward += reward

    episode_rewards.append(total_reward)

    if (episode + 1) % 100 == 0:

        print(
            f"Episode {episode+1}/{episodes} | "
            f"Reward = {total_reward}"
        )
import pandas as pd

os.makedirs("results", exist_ok=True)

pd.DataFrame(
    {"reward": episode_rewards}
).to_csv(
    "results/rewards.csv",
    index=False
)

# Save Q-table
os.makedirs("models", exist_ok=True)

with open("models/q_table.pkl", "wb") as f:
    pickle.dump(agent.q_table, f)

print("\nTraining Complete!")
print("Q-table saved to models/q_table.pkl")
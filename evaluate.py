from traffic_env import TrafficEnvironment
from q_learning_agent import QLearningAgent
import pickle
import pandas as pd


def run_fixed_time():

    env = TrafficEnvironment()

    state = env.reset()

    total_reward = 0
    total_queue = 0

    for step in range(100):

        action = (step // 5) % 2

        next_state, reward, done = env.step(action)

        total_reward += reward
        total_queue += -reward

        state = next_state

    avg_queue = total_queue / 100

    return avg_queue, total_reward


def run_rl():

    env = TrafficEnvironment()

    agent = QLearningAgent(epsilon=0)

    with open("models/q_table.pkl", "rb") as f:
        agent.q_table = pickle.load(f)

    state = env.reset()

    total_reward = 0
    total_queue = 0

    for step in range(100):

        action = agent.choose_action(state)

        next_state, reward, done = env.step(action)

        total_reward += reward
        total_queue += -reward

        state = next_state

    avg_queue = total_queue / 100

    return avg_queue, total_reward


fixed_queue, fixed_reward = run_fixed_time()
rl_queue, rl_reward = run_rl()

results = pd.DataFrame({
    "Metric": [
        "Avg Queue",
        "Reward"
    ],
    "Fixed_Time": [
        fixed_queue,
        fixed_reward
    ],
    "RL": [
        rl_queue,
        rl_reward
    ]
})

results.to_csv(
    "results/evaluation_results.csv",
    index=False
)

print(results)
print("\nSaved to results/evaluation_results.csv")
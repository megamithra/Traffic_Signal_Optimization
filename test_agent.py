from traffic_env import TrafficEnvironment
from q_learning_agent import QLearningAgent

env = TrafficEnvironment()
agent = QLearningAgent()

state = env.reset()

for step in range(20):

    action = agent.choose_action(state)

    next_state, reward, done = env.step(action)

    agent.update(
        state,
        action,
        reward,
        next_state
    )

    print(
        f"Step={step+1} "
        f"State={state} "
        f"Action={action} "
        f"Reward={reward}"
    )

    state = next_state

print("\nQ-Table Size:", len(agent.q_table))
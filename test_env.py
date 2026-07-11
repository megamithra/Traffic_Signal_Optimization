from traffic_env import TrafficEnvironment

env = TrafficEnvironment()

state = env.reset()

print("Initial State:", state)

for i in range(10):

    action = 0

    next_state, reward, done = env.step(action)

    print(
        f"Step {i+1} | State={next_state} | Reward={reward}"
    )
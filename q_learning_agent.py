import random


class QLearningAgent:

    def __init__(
        self,
        learning_rate=0.1,
        discount_factor=0.95,
        epsilon=0.1
    ):

        self.alpha = learning_rate
        self.gamma = discount_factor
        self.epsilon = epsilon

        self.q_table = {}

    def get_q_value(self, state, action):

        if (state, action) not in self.q_table:
            self.q_table[(state, action)] = 0.0

        return self.q_table[(state, action)]

    def choose_action(self, state):

        if random.random() < self.epsilon:
            return random.choice([0, 1])

        q0 = self.get_q_value(state, 0)
        q1 = self.get_q_value(state, 1)

        if q0 > q1:
            return 0

        elif q1 > q0:
            return 1

        else:
            return random.choice([0, 1])

    def update(self, state, action, reward, next_state):

        current_q = self.get_q_value(state, action)

        next_q = max(
            self.get_q_value(next_state, 0),
            self.get_q_value(next_state, 1)
        )

        new_q = current_q + self.alpha * (
            reward +
            self.gamma * next_q -
            current_q
        )

        self.q_table[(state, action)] = new_q
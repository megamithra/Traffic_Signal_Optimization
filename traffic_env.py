import random


class TrafficEnvironment:

    def __init__(self):

        self.max_queue = 20

        self.reset()

    def reset(self):

        self.north = random.randint(0, 5)
        self.south = random.randint(0, 5)
        self.east = random.randint(0, 5)
        self.west = random.randint(0, 5)

        return self.get_state()

    def get_state(self):

        return (
            self.discretize(self.north),
            self.discretize(self.south),
            self.discretize(self.east),
            self.discretize(self.west)
        )

    def discretize(self, queue):

        if queue <= 2:
            return 0

        elif queue <= 5:
            return 1

        elif queue <= 8:
            return 2

        elif queue <= 12:
            return 3

        else:
            return 4

    def step(self, action):

        # Uneven traffic patterns

        self.north += random.randint(0, 4)
        self.south += random.randint(0, 4)

        self.east += random.randint(0, 2)
        self.west += random.randint(0, 2)

        # Action 0 = North-South Green

        if action == 0:

            self.north = max(0, self.north - 4)
            self.south = max(0, self.south - 4)

        # Action 1 = East-West Green

        else:

            self.east = max(0, self.east - 4)
            self.west = max(0, self.west - 4)

        total_queue = (
            self.north +
            self.south +
            self.east +
            self.west
        )

        reward = -total_queue

        done = False

        next_state = self.get_state()

        return next_state, reward, done
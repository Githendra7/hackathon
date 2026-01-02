import random
import pickle

ACTIONS = [0, 1, 2, 3]

class QLearningAgent:
    def __init__(self, alpha=0.1, gamma=0.9, epsilon=0.2):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.q_table = {}

    def get_q(self, state, action):
        return self.q_table.get((state, action), 0.0)

    def choose_action(self, state):
        if random.random() < self.epsilon:
            return random.choice(ACTIONS)
        qs = [self.get_q(state, a) for a in ACTIONS]
        return ACTIONS[qs.index(max(qs))]

    def update(self, state, action, reward, next_state):
        max_next = max(self.get_q(next_state, a) for a in ACTIONS)
        current = self.get_q(state, action)
        self.q_table[(state, action)] = current + self.alpha * (
            reward + self.gamma * max_next - current
        )

    def save(self, path="q_table.pkl"):
        with open(path, "wb") as f:
            pickle.dump(self.q_table, f)

    def load(self, path="q_table.pkl"):
        with open(path, "rb") as f:
            self.q_table = pickle.load(f)

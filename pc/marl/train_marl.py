from q_learning_agent import QLearningAgent
import random

agent = QLearningAgent()

for episode in range(5000):
    state = (
        random.randint(0,2),
        random.randint(0,2),
        random.randint(0,2),
        random.randint(0,2)
    )

    action = agent.choose_action(state)

    # Simple simulated reward
    reward = 10
    if state[0] == 2 and action in [2]:  # assigning to hot robot
        reward = -20

    next_state = (
        random.randint(0,2),
        random.randint(0,2),
        random.randint(0,2),
        random.randint(0,2)
    )

    agent.update(state, action, reward, next_state)

agent.save("q_table.pkl")
print("Q-table trained and saved.")

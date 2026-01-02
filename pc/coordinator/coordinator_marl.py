from marl.q_learning_agent import QLearningAgent
from marl.state_encoder import encode_state

agent = QLearningAgent()
agent.load("q_table.pkl")

def marl_decide(robots):
    """
    robots = {
      "robot1": {"temperature": 42, "current_tasks": ["circle"], "state": "OVERHEATING"},
      "robot2": {"temperature": 34, "current_tasks": ["square"], "state": "NORMAL"}
    }
    """

    state = encode_state(
        robots["robot1"],
        robots["robot2"]
    )

    action = agent.choose_action(state)

    if action == 0:
        return None  # keep current allocation

    if action == 1:
        return {
            "robot1": ["circle"],
            "robot2": ["square"]
        }

    if action == 2:
        return {
            "robot1": ["circle", "square"],
            "robot2": []
        }

    if action == 3:
        return {
            "robot1": [],
            "robot2": ["circle", "square"]
        }

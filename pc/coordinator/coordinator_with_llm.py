from llm.llm_reasoner import generate_explanation

def handle_llm_reasoning(system_state):
    """
    system_state = {
      "robot1": {...},
      "robot2": {...},
      "marl_action": 3,
      "task_allocation": {"robot2": ["circle","square"]}
    }
    """

    explanation = generate_explanation(system_state)

    with open("../data/maintenance_report.txt", "a") as f:
        f.write("\n=============================\n")
        f.write(explanation)
        f.write("\n")

    print("\n[LLM EXPLANATION]")
    print(explanation)

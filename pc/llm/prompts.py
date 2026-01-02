FAULT_ANALYSIS_PROMPT = """
You are an industrial robotic supervisor.

Robot 1:
- Temperature: {r1_temp}
- State: {r1_state}
- Tasks: {r1_tasks}

Robot 2:
- Temperature: {r2_temp}
- State: {r2_state}
- Tasks: {r2_tasks}

MARL Decision:
- Action: {action}
- Allocation: {allocation}

Explain:
1. Failure cause
2. Task reassignment justification
3. Maintenance recommendation
"""

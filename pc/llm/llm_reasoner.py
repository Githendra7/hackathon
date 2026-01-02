from openai import OpenAI
from llm.prompts import FAULT_ANALYSIS_PROMPT

client = OpenAI()

def generate_explanation(state):
    prompt = FAULT_ANALYSIS_PROMPT.format(
        r1_temp=state["robot1"]["temperature"],
        r1_state=state["robot1"]["state"],
        r1_tasks=state["robot1"]["current_tasks"],
        r2_temp=state["robot2"]["temperature"],
        r2_state=state["robot2"]["state"],
        r2_tasks=state["robot2"]["current_tasks"],
        action=state["marl_action"],
        allocation=state["task_allocation"]
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content

from tools.local_llm import run_local_llm

def route(task: str):
    task_lower = task.lower()

    if "bug" in task_lower or "error" in task_lower:
        return "deepseek-coder:16b"

    if "optimize" in task_lower or "architecture" in task_lower:
        return "qwen3-coder:30b"

    return "qwen2.5-coder:14b"


def fake_claude_planner(user_input: str):
    # แทน Claude ชั่วคราว (mock)
    return f"""
Break this task into steps and implement:

{user_input}
"""


def agent(user_input: str):
    plan = fake_claude_planner(user_input)

    model = route(plan)

    result = run_local_llm(plan, model)

    return result


if __name__ == "__main__":
    task = input("Enter task: ")
    print(agent(task))
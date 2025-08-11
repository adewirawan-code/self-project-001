# role_constraint_prompt.py
# Generates a combined Role + Constraint prompt for LLM use

def create_prompt(role, task, constraints):
    prompt = f"You are {role}. Your task: {task}. Constraints: {constraints}."
    return prompt

if __name__ == "__main__":
    role = input("Enter the role: ")
    task = input("Enter the task: ")
    constraints = input("Enter the constraints (comma-separated): ")
    
    final_prompt = create_prompt(role, task, constraints)
    print("\nGenerated Prompt:\n")
    print(final_prompt)

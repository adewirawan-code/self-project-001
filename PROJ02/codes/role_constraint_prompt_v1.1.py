import os
from openai import OpenAI

def create_prompt(role, task, constraints):
    return f"You are {role}. Your task: {task}. Constraints: {constraints}."

def get_gpt_response(prompt):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model="gpt-5",  # replace with "gpt-5" when available on your API
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    role = input("Enter the role: ")
    task = input("Enter the task: ")
    constraints = input("Enter the constraints (comma-separated): ")
    
    final_prompt = create_prompt(role, task, constraints)
    print("\nGenerated Prompt:\n", final_prompt)
    
    print("\nGPT is thinking...\n")
    answer = get_gpt_response(final_prompt)
    print(answer)

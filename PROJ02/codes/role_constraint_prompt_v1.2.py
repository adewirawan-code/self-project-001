#!/usr/bin/env python3
# role_constraint_prompt.py
# Usage: python3 role_constraint_prompt.py

import os, json, time
try:
    from openai import OpenAI
except Exception:
    OpenAI = None

LOGFILE = "prompts_log.json"

def create_prompt(role, task, constraints, example=None):
    parts = []
    if role:
        parts.append(f"You are {role}.")
    parts.append(f"Task: {task}.")
    if constraints:
        parts.append(f"Constraints: {constraints}.")
    if example:
        parts.append(f"Example of desired style/output: {example}")
    return " ".join(parts)

def save_log(entry):
    logs = []
    if os.path.exists(LOGFILE):
        with open(LOGFILE, "r", encoding="utf-8") as f:
            try:
                logs = json.load(f)
            except:
                logs = []
    logs.append(entry)
    with open(LOGFILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, ensure_ascii=False, indent=2)

def call_openai(prompt):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None, "OPENAI_API_KEY not set. Skipping API call."
    if OpenAI is None:
        return None, "OpenAI library not installed."
    client = OpenAI(api_key=api_key)
    try:
        resp = client.chat.completions.create(
            model="gpt-4o",  # change to "gpt-5" if you have access
            messages=[{"role":"user","content":prompt}],
            temperature=0.6,
            max_tokens=500
        )
        text = resp.choices[0].message.content
        return text, None
    except Exception as e:
        return None, str(e)

def main():
    role = input("Enter the role (or leave blank): ").strip()
    task = input("Enter the task: ").strip()
    constraints = input("Enter constraints (comma-separated): ").strip()
    example = input("Enter a short example/output style (optional): ").strip()

    prompt = create_prompt(role, task, constraints, example if example else None)
    print("\n=== GENERATED PROMPT ===\n")
    print(prompt)
    print("\nAttempting to call OpenAI API (if configured)...\n")
    answer, error = call_openai(prompt)
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    entry = {"timestamp": timestamp, "prompt": prompt, "response": answer, "error": error}
    save_log(entry)

    if answer:
        print("=== MODEL RESPONSE ===\n")
        print(answer)
    else:
        print("No response. Error / skipped:")
        print(error)
    print(f"\nSaved to {LOGFILE}")

if __name__ == "__main__":
    main()

from openai import OpenAI
import os

def main():
    # Initialize client
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY") or input("Enter OpenAI API key: ").strip())

    # User inputs
    role = input("Enter your role (e.g., math tutor, chef): ").strip()
    task = input("Enter your task (e.g., explain integrals): ").strip()

    # Construct prompt
    prompt = f"""You are an experienced {role}. {task}
    Provide a comprehensive response including:
    1. Clear explanation of core concepts
    2. Step-by-step instructions
    3. Practical examples
    4. Professional tips"""

    try:
        # New API call structure
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1000
        )
        
        print("\n--- RESPONSE ---\n")
        print(response.choices[0].message.content)  # Note the new attribute path

    except Exception as e:
        print(f"\nError: {str(e)}")

if __name__ == "__main__":
    main()

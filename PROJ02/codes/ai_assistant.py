import openai
import os

def main():
    # User inputs
    role = input("Enter your role (e.g., math tutor, chef, programmer): ").strip()
    task = input("Enter your task (e.g., explain integrals, suggest recipes): ").strip()
    
    # Construct prompt following Rules 1-4
    prompt = (
        f"You are an experienced {role}. {task}\n\n"
        "Provide a comprehensive response including:\n"
        "1. Clear explanation of core concepts\n"
        "2. Step-by-step instructions\n"
        "3. Practical examples\n"
        "4. Professional tips"
    )
    
    # Get API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        api_key = input("Enter your OpenAI API key: ").strip()
        os.environ["OPENAI_API_KEY"] = api_key
    
    # Send prompt to OpenAI
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=1000
        )
        # Print response
        print("\n--- RESPONSE ---\n")
        print(response.choices[0].message['content'].strip())
        
    except Exception as e:
        print(f"\nError: {str(e)}")
        print("Please check your API key or network connection")

if __name__ == "__main__":
    main()

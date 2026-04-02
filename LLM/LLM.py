from transformers import pipeline

chatbot = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-1.5B-Instruct"
)

def get_llm_response(user_input: str) -> str:
    prompt = f"User: {user_input}\nAssistant:"

    response = chatbot(
    prompt,
    max_new_tokens=80,
    return_full_text=False
)
    
    return response[0]["generated_text"].strip().replace("\n", " ")()
    

if __name__ == "__main__":
    print("Modern AI Chatbot")
    print("Type 'quit' to stop.\n")

    while True:
        user = input("You: ")

        if user.lower() == "quit":
            print("Bot: Goodbye!")
            break

        print("Bot:", get_llm_response(user))
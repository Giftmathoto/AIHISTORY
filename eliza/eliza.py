import re
import random

# Define patterns and responses
patterns = [
    (r"Hello|Hi",
     ["Hello. How are you feeling today?",
      "Hi there. What’s on your mind?"]),

    (r"My name is (.*)",
     ["Nice to meet you %1. How are you feeling today?",
      "Hello %1, how can I help you today?"]),

    (r"I feel (.*)",
     ["Why do you feel %1?",
      "What makes you feel %1?",
      "How long have you felt %1?"]),

    (r"I am tired",
     ["Why are you feeling tired?",
      "Do you think you are getting enough rest?"]),

    (r"Because (.*)",
     ["Is that the real reason?",
      "Are there any other reasons why %1?"]),

    (r"My mother is (.*)",
     ["Tell me more about your mother.",
      "How does your mother being %1 affect you?"]),

    (r"I need (.*)",
     ["Why do you need %1?",
      "What would happen if you got %1?"]),

    (r"(.*) exam(s)?(.*)",
     ["Exams can be stressful. How are you preparing?",
      "Do exams make you anxious?"]),

    (r"quit",
     ["Goodbye! Take care."]),

    (r"(.*)",
     ["Can you tell me more about that?",
      "I see. Please continue.",
      "Why do you say that?"])
]

# Function to generate response
def get_eliza_response(user_input):
    for pattern, responses in patterns:
        match = re.match(pattern, user_input, re.IGNORECASE)
        if match:
            response = random.choice(responses)

            # Replace placeholders %1, %2, etc.
            for i in range(len(match.groups())):
                response = response.replace(f"%{i+1}", match.group(i+1))

            return response

    return "I’m not sure I understand."


# Main chatbot loop
if __name__ == "__main__":
    print("Custom ELIZA Chatbot")
    print("Type 'quit' to stop.\n")

    while True:
        user = input("You: ")

        if user.lower() == "quit":
            print("ELIZA: Goodbye!")
            break

        response = get_eliza_response(user)
        print("ELIZA:", response)
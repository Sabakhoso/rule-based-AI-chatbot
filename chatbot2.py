# Project 1: Rule-Based AI Chatbot
# DecodeLabs Industrial Training Kit | Batch 2026

responses = {
    "hello":      "Hey there! I'm DecoBot. How can I assist you today?",
    "hi":         "Hi! Great to see you. What's on your mind?",
    "how are you":"I'm running at 100% efficiency! Thanks for asking.",
    "help":       "Sure! You can ask me about: greetings, time, jokes, facts, or just say 'bye'.",
    "bye":        "Goodbye! Keep building awesome things. 🚀",
    "exit":       "Shutting down... See you next time!",
    "quit":       "Shutting down... See you next time!",
    "name":       "I'm DecoBot — your rule-based AI assistant at DecodeLabs.",
    "joke":       "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "fact":       "Fun fact: The first chatbot, ELIZA, was created in 1966 at MIT.",
    "time":       "I don't have a clock, but Python's datetime module does! Try: import datetime",
    "thanks":     "You're welcome! That's what I'm here for.",
}

EXIT_COMMANDS = {"exit", "quit", "bye"}

# ── PHASE 1: INPUT & SANITIZATION ───────────────────────────
def get_clean_input():
    raw_input = input("You: ")
    clean_input = raw_input.lower().strip()
    return clean_input

# ── PHASE 2: PROCESS (Intent Matching) ──────────────────────
def process(user_input):
    # Check for partial keyword matches (smarter than exact-only)
    for key in responses:
        if key in user_input:
            return responses[key]
    # FALLBACK: default response for unknowns
    return responses.get(user_input, "I don't understand that yet. Try asking for 'help'.")

# ── PHASE 3: OUTPUT (The Feedback Loop) ─────────────────────
def chatbot():
    print("=" * 50)
    print("  DecoBot — Rule-Based AI Chatbot")
    print("  Type 'help' for options | 'exit' to quit")
    print("=" * 50)

    # HEARTBEAT: The Infinite Loop
    while True:
        user_input = get_clean_input()

        # EXIT STRATEGY: Clean break command
        if user_input in EXIT_COMMANDS:
            print(f"DecoBot: {responses[user_input]}")
            break

        # Generate and display response
        reply = process(user_input)
        print(f"DecoBot: {reply}")

# ── ENTRY POINT ──────────────────────────────────────────────
if __name__ == "__main__":
    chatbot()

# responses = {
#     'hello' : 'Hi there! Iam DecoBot, How can i assist you today',
#     'hi' : 'Hi! Great to see you. Whats on your mind?',
#     'how are you' : 'Iam running at 100% efficiency! Thankyou for asking',
#     'help' : 'Sure! You can ask me about: greetings, jokes, facts or just say BYE. ',
#     'bye' : 'Goodbye! Keep building Amazing things',
#     "exit":       "Shutting down... See you next time!",
#     "quit":       "Shutting down... See you next time!",
#     "name":       "I'm DecoBot — your rule-based AI assistant at DecodeLabs.",
#     "joke":       "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
#     "fact":       "Fun fact: The first chatbot, ELIZA, was created in 1966 at MIT.",
#     "time":       "I don't have a clock, but Python's datetime module does! Try: import datetime",
#     "thanks":     "You're welcome! That's what I'm here for.",

# }

# EXIT_COMMANDS = {"exit", "quit", "bye"}
# # Phase 1 input and sanitization
# def get_clean_input():
#     raw_input = input("You: ")
#     clean_input = raw_input.lower().strip()
#     return clean_input

# # Phase 2 intent matching
# def process(user_input):
#     # check for partial keyword matches
#     for key in responses:
#         if key in user_input:
#             return responses[key]
#     #default response
#     return responses.get(user_input, "I dont understand this yet! Try asking for 'help'.") 

# # Phase 3 ouput/feedback loop
# def chatbot():
#     print("=" * 50)
#     print("  DecoBot - Rule Based AI Chatbot")
#     print("  Type 'help' for options | 'exit' to quit")
#     print("=" * 50)

# # infinite loop
#     while true:
#          user_input = get_clean_input

#     # EXIT strategy
#     if user_input in EXIT_COMMANDS:
#         print(f"DECOBot: {responses[user_input]}")
#         break

#     # generate and display response
#     reply = process(user_input)
#     print(f"DecoBot: {reply}")

# if __name__ == "__main__":
#     chatbot()



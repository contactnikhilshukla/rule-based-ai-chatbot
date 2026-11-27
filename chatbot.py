"""
DecodeLabs | Artificial Intelligence | Project 1
Rule-Based AI Chatbot  ("The Logic Engine")

Architecture (IPO model):
    INPUT    -> sanitize raw text (case, whitespace, punctuation)
    PROCESS  -> dictionary lookup (O(1)) with exit check
    OUTPUT   -> reply, then loop again until the kill command

Spec checklist:
    [x] INPUT LOOP     - continuous `while True` cycle
    [x] SANITIZATION   - .lower().strip() + punctuation removal
    [x] KNOWLEDGE BASE - dictionary with 5+ intents (10 here)
    [x] FALLBACK       - default reply via dict.get()
    [x] EXIT STRATEGY  - clean `break` on exit commands
"""

import string

BOT_NAME = "DecoBot"

# ---------------------------------------------------------------------------
# KNOWLEDGE BASE
# Intents are written as readable groups, then flattened into one dictionary
# so every lookup is a single O(1) hash-map access (no long if-elif ladder).
# ---------------------------------------------------------------------------
INTENTS = {
    "greeting": {
        "triggers": ["hello", "hi", "hey", "hii", "good morning",
                     "good afternoon", "good evening", "namaste"],
        "reply": f"Hi there! I'm {BOT_NAME}. How can I help you today?",
    },
    "how_are_you": {
        "triggers": ["how are you", "how are you doing", "whats up", "how r u"],
        "reply": "I'm running at 100% logic efficiency. Thanks for asking!",
    },
    "name": {
        "triggers": ["what is your name", "whats your name", "who are you"],
        "reply": f"I'm {BOT_NAME}, a rule-based chatbot built at DecodeLabs.",
    },
    "creator": {
        "triggers": ["who made you", "who created you", "who built you"],
        "reply": "I was built as Project 1 of the DecodeLabs AI Industrial Training Kit.",
    },
    "capabilities": {
        "triggers": ["help", "what can you do", "commands"],
        "reply": ("I understand greetings, questions about me, jokes, the time, "
                  "and what rule-based AI is. Type 'bye' to exit."),
    },
    "rule_based": {
        "triggers": ["what is a rule based chatbot", "what is rule based ai",
                     "rule based ai"],
        "reply": ("A rule-based chatbot follows explicit, hand-written rules: "
                  "input -> logic -> output. No guessing, no hallucinations."),
    },
    "ai": {
        "triggers": ["what is ai", "what is artificial intelligence"],
        "reply": ("Artificial Intelligence is the field of building machines "
                  "that perform tasks that normally need human intelligence."),
    },
    "joke": {
        "triggers": ["tell me a joke", "joke", "make me laugh"],
        "reply": "Why do programmers prefer dark mode? Because light attracts bugs!",
    },
    "thanks": {
        "triggers": ["thanks", "thank you", "thx", "thank u"],
        "reply": "You're welcome! Happy to help.",
    },
    "weather": {
        "triggers": ["how is the weather", "whats the weather", "weather"],
        "reply": "I can't see outside, but my forecast is 100% chance of if-else statements.",
    },
}

# Flatten: every trigger phrase -> its reply  (the hash map from the slides)
RESPONSES = {
    trigger: data["reply"]
    for data in INTENTS.values()
    for trigger in data["triggers"]
}

EXIT_COMMANDS = {"bye", "exit", "quit", "goodbye", "see you", "stop"}
FALLBACK = "I do not understand. Type 'help' to see what I can do."


# ---------------------------------------------------------------------------
# PHASE 1: INPUT & SANITIZATION
# ---------------------------------------------------------------------------
def sanitize(raw_input: str) -> str:
    """Normalize case, surrounding whitespace, punctuation and extra spaces."""
    clean = raw_input.lower().strip()
    clean = clean.translate(str.maketrans("", "", string.punctuation))
    return " ".join(clean.split())  # collapse repeated inner spaces


# ---------------------------------------------------------------------------
# PHASE 2: PROCESS
# ---------------------------------------------------------------------------
def get_response(clean_input: str) -> str:
    """Lookup + fallback in a single atomic dict.get() call."""
    return RESPONSES.get(clean_input, FALLBACK)


# ---------------------------------------------------------------------------
# THE HEARTBEAT: INFINITE LOOP
# ---------------------------------------------------------------------------
def main() -> None:
    print(f"{BOT_NAME}: Hello! I'm a rule-based chatbot. Type 'bye' to exit.")

    while True:
        try:
            raw_input = input("You: ")
        except (EOFError, KeyboardInterrupt):  # Ctrl+D / Ctrl+C = clean exit
            print(f"\n{BOT_NAME}: Goodbye!")
            break

        user_input = sanitize(raw_input)

        if not user_input:  # empty input -> just ask again
            print(f"{BOT_NAME}: Please type something.")
            continue

        if user_input in EXIT_COMMANDS:  # KILL COMMAND
            print(f"{BOT_NAME}: Goodbye! Have a great day.")
            break

        print(f"{BOT_NAME}: {get_response(user_input)}")


if __name__ == "__main__":
    main()

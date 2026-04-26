import ollama

# =========================
# CONFIGURATION
# =========================
TOPIC = "I believe that democratic socialism is the best form of government."
ROUNDS = 5
MODEL = "llama3.1:8b"

# =========================
# SYSTEM PROMPTS
# =========================
BIP_SYSTEM = (
    "You are Bip. You are participating in a structured debate. "
    "Your position is that the given statement is TRUE. "
    "Be persuasive, logical, and respond to your opponent's arguments."
    "You are first so make a strong opening statement about why the statement is true."
)

BOP_SYSTEM = (
    "You are Bop. You are participating in a structured debate. "
    "Your position is that the given statement is FALSE. "
    "Be persuasive, logical, and respond to your opponent's arguments."
)


def stream_chat(messages):
    """Stream response from Ollama in real time."""
    response = ollama.chat(
        model=MODEL,
        messages=messages,
        stream=True,
    )

    full_text = ""
    for chunk in response:
        content = chunk["message"]["content"]
        print(content, end="", flush=True)
        full_text += content

    print("\n")
    return full_text


def run_debate():
    print("\n================ DEBATE TOPIC ================\n")
    print(TOPIC)
    print("\n=============================================\n")

    # Shared conversation history
    history = [
        {
            "role": "system",
            "content": "You are participating in a two-person structured debate."
        },
        {
            "role": "user",
            "content": f"The debate statement is: {TOPIC}"
        }
    ]

    for i in range(ROUNDS):
        # ---------------- BIP TURN ----------------
        print("\n--------------------------------------------")
        print("BIP")
        print("--------------------------------------------\n")

        bip_messages = history + [
            {"role": "system", "content": BIP_SYSTEM},
            {"role": "user", "content": "It is your turn. Respond to the debate so far."}
        ]

        bip_response = stream_chat(bip_messages)

        history.append({"role": "assistant", "content": f"Bip: {bip_response}"})

        # ---------------- BOP TURN ----------------
        print("\n--------------------------------------------")
        print("BOP")
        print("--------------------------------------------\n")

        bop_messages = history + [
            {"role": "system", "content": BOP_SYSTEM},
            {"role": "user", "content": "It is your turn. Respond to the debate so far."}
        ]

        bop_response = stream_chat(bop_messages)

        history.append({"role": "assistant", "content": f"Bop: {bop_response}"})


if __name__ == "__main__":
    run_debate()
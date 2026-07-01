import ollama

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": "You are a tier-1 SOC analyst. Explain what a 'Brute Force' attack means in one sentence.",
        }
    ],
)

print("AI Response:\n", response["message"]["content"])

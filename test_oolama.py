import ollama

MODEL = "studybuddy"  # the name you gave in `ollama create`

response = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": "What is a Python dictionary?"}],
)

print(response["message"]["content"])

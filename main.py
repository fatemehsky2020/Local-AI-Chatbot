
from llama_cpp import Llama
from pathlib import Path
from agent.knowledge_base import get_context

# Load the local language model
model = Llama(
    model_path="./models/qwen2.5-1.5b-instruct-q3_k_m.gguf",
    n_ctx=2048,
    n_threads=2,
    verbose=False
)

# Load system prompt
system_prompt = Path(
    "prompts/system_prompt.txt"
).read_text(encoding="utf-8")

print("\nAI Engineering Specialist Agent is ready!")
print("Type 'exit' to stop.\n")

messages = [
    {"role": "system", "content": system_prompt}
]

while True:
    question = input("\nYou: ")

    if question.lower().strip() == "exit":
        print("Goodbye!")
        break

    # Retrieve relevant knowledge
    context = get_context(question)
    print("\n--- Retrieved Knowledge ---")
    print(context)
    print("---------------------------\n")
    # Add user question and retrieved context
    user_message = f"""
Use the following retrieved knowledge to answer the question.

Knowledge:
{context}

Question:
{question}

Instructions:
- Use the retrieved knowledge when relevant.
- Explain the answer clearly.
- If the retrieved knowledge is insufficient, say so.
"""

    messages.append({
        "role": "user",
        "content": user_message
    })

    # Generate response
    response = model.create_chat_completion(
        messages=messages,
        max_tokens=250,
        temperature=0.5
    )

    answer = response["choices"][0]["message"]["content"]

    print("\nAI:", answer)

    messages.append({
        "role": "assistant",
        "content": answer
    })

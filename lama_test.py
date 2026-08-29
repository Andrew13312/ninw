import os
from groq import Groq

client = Groq()

completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",  # Updated to an active flagship model on Groq
    messages=[
        {
            "role": "user",
            "content": "Give me a one-sentence fun fact about space."
        }
    ]
)

print(completion.choices[0].message.content)
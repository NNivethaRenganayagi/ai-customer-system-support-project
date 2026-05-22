from openai import OpenAI

from dotenv import load_dotenv

import os


load_dotenv()


client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_API_KEY")
)


def generate_response(query):

    completion = client.chat.completions.create(
        model="meta/llama-3.1-70b-instruct",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional AI customer "
                    "support assistant."
                )
            },
            {
                "role": "user",
                "content": query
            }
        ],
        temperature=0.3,
        max_tokens=300
    )

    return completion.choices[0].message.content
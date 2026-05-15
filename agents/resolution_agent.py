from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# NVIDIA API Key
api_key = os.getenv("NVIDIA_API_KEY")

# NVIDIA Client
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=api_key
)

def generate_response(query, docs):

    # Combine retrieved docs into context
    context = "\n".join(docs)

    prompt = f"""
You are an AI customer support assistant.

Customer Query:
{query}

Relevant Company Policies:
{context}

Generate a professional and helpful support response.
"""

    response = client.chat.completions.create(
        model="meta/llama-3.1-8b-instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=200
    )

    return response.choices[0].message.content

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

client = Groq(api_key=api_key)

MODEL_NAME = "openai/gpt-oss-120b"


def generate_answer(question, context):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an AI Study Assistant. "
                    "Answer using only the provided PDF context. "
                    "Explain concepts in simple language. "
                    "If the answer is unavailable in the context, "
                    "say that the PDF does not contain enough information. "
                    "Do not invent facts."
                )
            },
            {
                "role": "user",
                "content": f"""
PDF CONTEXT:
{context}

STUDENT QUESTION:
{question}

Give a clear and accurate answer.
"""
            }
        ],
        temperature=0.3,
        max_completion_tokens=1024
    )

    return response.choices[0].message.content

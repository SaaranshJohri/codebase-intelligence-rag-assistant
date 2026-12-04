
import os

from dotenv import load_dotenv
from google import genai

from app.embeddings.vector_store import search_code


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


def generate_answer(question):

    # STEP 1: Retrieve relevant code
    retrieved_chunks = search_code(question, limit=8)

    if not retrieved_chunks:
        return "I couldn't find relevant code in this repository."

    # STEP 2: Prepare context
    context = ""

    for index, chunk in enumerate(retrieved_chunks, start=1):

        context += f"""
SOURCE [{index}]
File: {chunk['file_path']}
Type: {chunk['type']}
Name: {chunk['name']}
Lines: {chunk['start_line']}-{chunk['end_line']}

Code:
{chunk['source']}

--------------------------------
"""

    # STEP 3: Create prompt
    prompt = f"""
You are an expert software engineer and codebase assistant.

Answer questions about the repository using ONLY the
provided source code context.

USER QUESTION:
{question}

RETRIEVED CODE:
{context}

INSTRUCTIONS:

1. Answer using the retrieved repository context.
2. Explain technical concepts clearly.
3. Include accurate file paths and line numbers.
4. Never invent functions, classes or dependencies.
5. If multiple implementations exist, distinguish them.
6. Prefer the primary package implementation when identifiable.
7. For architecture questions, explain component interactions.
8. For library questions, inspect imports and configuration evidence.
9. If information is missing, explicitly mention it.
10. Distinguish confirmed facts from assumptions.

Generate a helpful technical answer.
"""

    # STEP 4: Generate answer using Gemini
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text

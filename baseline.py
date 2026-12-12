import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv()

print("API key loaded:", bool(os.getenv("GEMINI_API_KEY")))

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

BASE_DIR = Path(__file__).parent


def load_kb():
    kb_folder = BASE_DIR / "kb"

    documents = []

    for file in kb_folder.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            documents.append(f.read())

    return "\n\n".join(documents)


def call_llm(question, knowledge_base):

    prompt = f"""
You are Brew Buddy, the customer assistant for Daily Brew.

Answer using only the provided knowledge base.
If the answer is not available, say you do not have that information.
Do not invent prices, policies, or medical advice.
Be friendly and helpful.

KNOWLEDGE BASE:
{knowledge_base}

CUSTOMER QUESTION:
{question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    text = response.text

    tok_in = response.usage_metadata.prompt_token_count
    tok_out = response.usage_metadata.candidates_token_count

    return text, tok_in, tok_out


def answer(question):

    knowledge_base = load_kb()

    start_time = time.time()

    text, tok_in, tok_out = call_llm(
        question,
        knowledge_base
    )

    latency = time.time() - start_time

    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_seconds": round(latency, 2)
    }


if __name__ == "__main__":

    questions_file = BASE_DIR / "eval" / "questions.txt"

    with open(questions_file, "r", encoding="utf-8") as f:
        questions = [line.strip() for line in f if line.strip()]

    results = [answer(q) for q in questions]

    results_folder = BASE_DIR / "results"
    results_folder.mkdir(exist_ok=True)

    output_file = results_folder / "results_baseline.json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)

    print("Baseline evaluation completed!")

    print(f"Total questions: {len(results)}")

    print(f"Results saved to: {output_file}")
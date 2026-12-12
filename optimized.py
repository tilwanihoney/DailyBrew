
import os
import json
import time
import re
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

BASE_DIR = Path(__file__).parent


# Load Knowledge Base
def load_kb():
    kb_folder = BASE_DIR / "kb"

    documents = []

    for file in kb_folder.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            documents.append({
                "filename": file.name,
                "content": f.read()
            })

    return documents


# Retrieve Relevant Documents
def retrieve_documents(question, documents):

    question_words = set(
        re.findall(r"\b[a-zA-Z]{3,}\b", question.lower())
    )

    scored_documents = []

    for document in documents:

        content_words = set(
            re.findall(
                r"\b[a-zA-Z]{3,}\b",
                document["content"].lower()
            )
        )

        score = len(question_words.intersection(content_words))

        if score > 0:
            scored_documents.append((score, document))

    scored_documents.sort(
        key=lambda item: item[0],
        reverse=True
    )

    # Retrieve only the top 3 relevant documents
    selected_documents = [
        document
        for score, document in scored_documents[:3]
    ]

    # Fallback if no matching documents are found
    if not selected_documents:
        selected_documents = documents[:2]

    return "\n\n".join(
        document["content"]
        for document in selected_documents
    )


# Gemini API Call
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


# Answer a Customer Question
def answer(question, documents):

    start_time = time.time()

    knowledge_base = retrieve_documents(
        question,
        documents
    )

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


# Run Evaluation Only When File Is Executed Directly
if __name__ == "__main__":

    questions_file = BASE_DIR / "eval" / "questions.txt"

    with open(questions_file, "r", encoding="utf-8") as f:
        questions = [
            line.strip()
            for line in f
            if line.strip()
        ]

    documents = load_kb()

    results = []

    for question in questions:

        result = answer(question, documents)

        results.append(result)

        print(
            f"Completed {len(results)}/{len(questions)} questions"
        )

        time.sleep(5)

    # Save Evaluation Results
    results_folder = BASE_DIR / "results"
    results_folder.mkdir(exist_ok=True)

    output_file = results_folder / "results_optimized.json"

    with open(output_file, "w", encoding="utf-8") as f:

        json.dump(
            results,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("Optimized evaluation completed!")
    print(f"Total questions: {len(results)}")
    print(f"Results saved to: {output_file}")

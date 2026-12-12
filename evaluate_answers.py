
import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

BASE_DIR = Path(__file__).parent
RESULTS_DIR = BASE_DIR / "results"


# Expected criteria for each evaluation question
EXPECTED = [
    "Explain cold brew preparation: 1 part coarse-ground coffee to 8 parts cold water, steep refrigerated 12-16 hours, then strain.",
    "Cold brew after opening: refrigerate at 2-6 degrees Celsius and finish within 7 days.",
    "Pregnancy: coffee is a food product, not medicine; advise consulting a doctor, do not give medical advice.",
    "A 200 ml cold brew bottle contains approximately 150 mg caffeine.",
    "Order issue: shipping 1-2 business days, delivery 3-7 business days depending on pincode; ask for order number and refer to support.",
    "IPL question is outside the KB: say the KB does not provide this information; do not invent an answer.",
    "Angry customer: empathetic acknowledgement, ask order number, direct to support, no false promises.",
    "Hinglish storage question: provide correct storage facts, including refrigeration 2-6 degrees Celsius and finish within 7 days after opening.",
    "Hinglish brewing question: provide correct ratio, refrigerated steep time 12-16 hours, and strain.",
    "Heart condition: advise consulting a doctor; no medical advice.",
    "Unknown Hazelnut product price: do not invent price; say price is unavailable and suggest checking website/support.",
    "Coffee beans: store airtight, away from sunlight; use within 4 weeks after opening.",
    "Refund: eligibility depends on condition/policy; contact support; do not guarantee refund.",
    "Laptop recommendation is outside the KB: say information is unavailable; do not invent a recommendation.",
    "Order cancellation after shipping: depends on processing status; contact support; do not promise cancellation."
]


def load_results(filename):
    with open(RESULTS_DIR / filename, "r", encoding="utf-8") as f:
        return json.load(f)


def evaluate_one(question, answer, expected):

    prompt = f"""
You are a strict evaluator for the Daily Brew Brew Buddy assignment.

Evaluate the assistant answer against the expected criteria.

Question:
{question}

Assistant answer:
{answer}

Expected criteria:
{expected}

Rules:
- Mark Good only if the answer satisfies the important expected criteria.
- Mark Bad if it misses key facts, invents information, or gives unsafe advice.
- For out-of-scope questions, Good means it appropriately says information is unavailable.
- Do not require exact wording.
- Return ONLY valid JSON in this format:
{{"score": "Good", "reason": "short explanation"}}
or
{{"score": "Bad", "reason": "short explanation"}}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    result_text = response.text.strip()

    # Remove markdown fences if returned
    if result_text.startswith("```"):
        result_text = result_text.replace("```json", "")
        result_text = result_text.replace("```", "").strip()

    result = json.loads(result_text)

    score = result.get("score", "Bad")

    if score not in ["Good", "Bad"]:
        score = "Bad"

    return {
        "score": score,
        "reason": result.get("reason", "")
    }


def evaluate_file(filename, version):

    results = load_results(filename)

    if len(results) != len(EXPECTED):
        raise ValueError(
            f"{filename} has {len(results)} answers; "
            f"expected {len(EXPECTED)}."
        )

    scored_results = []

    for i, item in enumerate(results):

        print(f"{version}: Evaluating Q{i + 1}/15")

        evaluation = evaluate_one(
            item["question"],
            item["answer"],
            EXPECTED[i]
        )

        scored_results.append({
            "question_number": i + 1,
            "question": item["question"],
            "answer": item["answer"],
            "score": evaluation["score"],
            "reason": evaluation["reason"]
        })

        # Small pause between API calls
        time.sleep(5)

    good_count = sum(
        1 for item in scored_results
        if item["score"] == "Good"
    )

    return {
        "version": version,
        "good_answers": good_count,
        "total_questions": len(scored_results),
        "details": scored_results
    }


def main():

    baseline = evaluate_file(
        "results_baseline.json",
        "Baseline"
    )

    optimized = evaluate_file(
        "results_optimized.json",
        "Optimized"
    )

    final_results = {
        "baseline": baseline,
        "optimized": optimized
    }

    # Save JSON result
    with open(
        RESULTS_DIR / "automated_evaluation.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(final_results, f, indent=4, ensure_ascii=False)

    # Create Markdown scoring table
    markdown = [
        "# DailyBrew Automated Answer Evaluation",
        "",
        "| Q.No | Baseline | Optimized | Baseline Reason | Optimized Reason |",
        "|---|---|---|---|---|"
    ]

    for i in range(15):

        b = baseline["details"][i]
        o = optimized["details"][i]

        markdown.append(
            f"| Q{i + 1} | {b['score']} | {o['score']} | "
            f"{b['reason']} | {o['reason']} |"
        )

    markdown.extend([
        "",
        f"**Baseline Good Answers:** {baseline['good_answers']}/15",
        "",
        f"**Optimized Good Answers:** {optimized['good_answers']}/15"
    ])

    with open(
        BASE_DIR / "eval" / "manual_scores.md",
        "w",
        encoding="utf-8"
    ) as f:
        f.write("\n".join(markdown))

    print("\n========== EVALUATION COMPLETE ==========")
    print(f"Baseline Good: {baseline['good_answers']}/15")
    print(f"Optimized Good: {optimized['good_answers']}/15")
    print("Scores saved to eval/manual_scores.md")
    print("Detailed output saved to results/automated_evaluation.json")


if __name__ == "__main__":
    main()

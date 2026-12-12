
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
RESULTS_DIR = BASE_DIR / "results"


def load_results(filename):
    with open(RESULTS_DIR / filename, "r", encoding="utf-8") as f:
        return json.load(f)


def calculate_metrics(results):

    total = len(results)

    avg_input = sum(
        r["input_tokens"] for r in results
    ) / total

    avg_output = sum(
        r["output_tokens"] for r in results
    ) / total

    avg_latency = sum(
        r["latency_seconds"] for r in results
    ) / total

    # Gemini 3.5 Flash-Lite standard API pricing:
    # Input: $0.30 per 1 million tokens
    # Output: $2.50 per 1 million tokens

    cost_per_1000 = (
        avg_input * 1000 * 0.30 / 1_000_000
        +
        avg_output * 1000 * 2.50 / 1_000_000
    )

    return {
        "total_questions": total,
        "avg_input_tokens": round(avg_input, 2),
        "avg_output_tokens": round(avg_output, 2),
        "avg_latency_seconds": round(avg_latency, 2),
        "estimated_cost_per_1000_questions_usd": round(
            cost_per_1000, 6
        )
    }


baseline = load_results("results_baseline.json")
optimized = load_results("results_optimized.json")

baseline_metrics = calculate_metrics(baseline)
optimized_metrics = calculate_metrics(optimized)

print("\n========== BASELINE METRICS ==========")
print(json.dumps(baseline_metrics, indent=4))

print("\n========== OPTIMIZED METRICS ==========")
print(json.dumps(optimized_metrics, indent=4))

comparison = {
    "baseline": baseline_metrics,
    "optimized": optimized_metrics
}

with open(
    RESULTS_DIR / "comparison_metrics.json",
    "w",
    encoding="utf-8"
) as f:
    json.dump(comparison, f, indent=4)

print("\nComparison saved to results/comparison_metrics.json")

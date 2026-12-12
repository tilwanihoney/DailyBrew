# AGENTS.md — DailyBrew

## Project Overview
DailyBrew is a coffee customer-support question-answering system using a knowledge base and Google Gemini API.

## Project Structure
- `data/` — JSON product data and offer configuration.
- `templates/` — Website HTML templates, if applicable.
- `baseline.py` — Baseline LLM implementation.
- `optimized.py` — Optimized implementation using keyword-based retrieval.
- `app.py` — Application entry point.
- `kb/` — Knowledge base text documents.
- `eval/` — Evaluation questions and expected answers.
- `results/` — Generated evaluation and comparison results.
- `ai-logs/` — AI usage logs.
- `requirements.txt` — Python dependencies.
- `README.md` — Project documentation.
- `AI_NOTES.md` — AI usage documentation.

## Instructions for AI Agents
- Use Python for implementation.
- Use the Google Gemini API for answer generation.
- Load API keys from `.env`.
- Never hardcode API keys in source code.
- Use the existing knowledge base for DailyBrew-specific answers.
- Do not invent product prices, policies, or order information.
- If information is missing, state that it is unavailable.
- Keep answers concise and customer-friendly.
- For medical questions, avoid diagnosis and recommend consulting a qualified professional.
- For unrelated questions, politely state that the system supports DailyBrew-related queries.
- Preserve the existing project structure.
- Do not modify evaluation questions or expected criteria without permission.

## Evaluation
- Run `python baseline.py` to evaluate the baseline system.
- Run `python optimized.py` to evaluate the optimized system.
- Run `python compare_results.py` to compare performance metrics.
- Run `python evaluate_answers.py` to evaluate answer quality.

## Environment
- Python
- Google Gemini API
- `google-genai`
- `python-dotenv`
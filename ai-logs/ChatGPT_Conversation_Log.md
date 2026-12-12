# ChatGPT Conversation Log — DailyBrew

## AI Tool
ChatGPT

## Project
DailyBrew — Associate Software Engineer Assignment

---

## Log 1: JSON-Driven Product Page

**User Request:**
Help implement a JSON-driven product page for DailyBrew using Flask. Product information should be stored in separate JSON files.

**AI Assistance:**
- Suggested separate JSON files for products.
- Assisted in updating `app.py` to load product data using Python's JSON module.
- Assisted in implementing offer configuration with start and end dates.
- Helped preserve the existing webpage design.

**Implementation Outcome:**
Product data was moved into separate JSON files. The website was tested by changing product prices in JSON and checking the displayed price.

---

## Log 2: Offer Configuration

**User Request:**
Help configure an offer banner that automatically appears and disappears according to configured dates.

**AI Assistance:**
- Assisted in creating `offer_config.json`.
- Explained how to configure the offer start and end dates.
- Helped test the banner's date-based visibility.

**Implementation Outcome:**
The offer banner was tested by changing the start date to a future date. The banner disappeared as expected. The original dates were restored.

---

## Log 3: Baseline RAG Implementation

**User Request:**
Help implement and run the baseline DailyBrew question-answering system.

**AI Assistance:**
- Assisted with Python implementation.
- Helped configure Gemini API access through environment variables.
- Explained the evaluation process.

**Implementation Outcome:**
The baseline system was executed successfully on 15 evaluation questions. Results were saved in `results/results_baseline.json`.

---

## Log 4: Optimized RAG Implementation

**User Request:**
Help implement an optimized RAG system using keyword-based retrieval.

**AI Assistance:**
- Assisted in implementing keyword-based knowledge retrieval.
- Helped select relevant knowledge base documents before generating answers.
- Assisted in comparing the baseline and optimized systems.

**Implementation Outcome:**
The optimized system successfully processed 15 questions. Results were saved in `results/results_optimized.json`.

---

## Log 5: Automated and Manual Evaluation

**User Request:**
Help evaluate the baseline and optimized systems and understand the performance metrics.

**AI Assistance:**
- Assisted with evaluation scripts.
- Helped interpret token usage, latency, estimated cost, and answer quality.
- Explained the difference between automated evaluation using Gemini as an LLM judge and manual evaluation.

**Evaluation Results:**

| System | Good Answers |
|---|---:|
| Baseline | 14/15 (93.33%) |
| Optimized | 12/15 (80%) |

**Implementation Outcome:**
Both automated and manual evaluation were completed. The manually reviewed scores matched the automated evaluation scores.

---

## Log 6: Documentation

**User Request:**
Help prepare README.md, AGENTS.md, AI_NOTES.md, and project setup instructions.

**AI Assistance:**
- Assisted in integrating the Ask DailyBrew AI question-answering feature into the Flask website.
- Helped connect the frontend question box with the optimized RAG backend using the Flask API.
- Assisted in improving the website's UI and styling.
- Assisted in documenting project structure.
- Helped prepare performance evaluation documentation.
- Helped write setup and execution instructions.
- Assisted in documenting AI usage and human contributions.
- Helped configure `.env.example` and `.gitignore`.

**Implementation Outcome:**
Project documentation was updated, and the main execution commands were tested.

---

## Human Verification

The project owner:
- Executed the Flask application.
- Executed the baseline and optimized RAG scripts.
- Verified the product page.
- Tested JSON-driven product price changes.
- Tested offer date visibility.
- Reviewed the evaluation results.
- Manually evaluated the answers.
- Made final project and documentation decisions.
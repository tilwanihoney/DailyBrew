# AI Usage Notes — DailyBrew

## AI Tools Used
- Google Gemini API
- ChatGPT

## How AI Was Used
- Assisted in integrating the Ask DailyBrew AI question-answering feature into the Flask website using the optimized RAG backend.
- Assisted in understanding the assignment requirements.
- Helped create and debug Python scripts.
- Assisted in implementing the baseline and optimized RAG systems.
- Helped implement the JSON-driven product page using Flask.
- Assisted in preparing evaluation scripts and documentation.
- Helped interpret performance metrics.

## Human Contributions
- Created and organized the DailyBrew knowledge base.
- Prepared evaluation questions and expected answer criteria.
- Set up the project environment and API configuration.
- Executed the scripts and reviewed their results.
- Manually evaluated the baseline and optimized answers.
- Made project decisions and verified the outputs.

## AI Mistakes and Corrections

### 1. Hardcoded Product Data
- **AI mistake:** The initial Flask implementation stored product details directly in `app.py`.
- **How it was caught:** The assignment required separate JSON files for product data.
- **Correction:** Product data was moved into separate JSON files, and `app.py` was updated to load the data using Python's `json` module.
- **Verification:** Changing the product price in the JSON file changed the displayed website price.

### 2. Incomplete FAQ Data
- **AI mistake:** The initial Hazelnut Cold Brew JSON file contained only two FAQs.
- **How it was caught:** The assignment required four FAQs per product.
- **Correction:** Two additional FAQs were added to the Hazelnut Cold Brew JSON file.
- **Verification:** The website was restarted and checked to confirm that all four FAQs were displayed.

### 3. Reliance on Automated Evaluation
- **Suboptimal approach:** Automated evaluation was initially used to judge answer quality.
- **How it was caught:** The assignment required manual evaluation of the answers.
- **Correction:** The baseline and optimized answers were reviewed manually against the expected criteria, and Good/Bad labels were checked.
- **Result:** The manually reviewed scores were Baseline 14/15 (93.33%) and Optimized 12/15 (80%).

## Human Decision Against an AI Suggestion

I decided to retain the existing DailyBrew webpage design instead of changing its visual appearance during the JSON integration.

**Reason:** The existing webpage was already working. I focused on meeting the assignment's JSON-driven data requirements while preserving the working design and avoiding unnecessary changes.

## Limitations
- Automated answer evaluation may not always be fully accurate.
- Keyword-based retrieval may miss relevant documents.
- Performance and cost metrics are estimates.
- The optimized system's answer quality was lower than the baseline in the current evaluation.

## Evaluation Results

### Automated Evaluation
Automated evaluation was performed using the Gemini LLM judge on 15 test questions.

- Baseline: 14/15 Good answers (93.33%).
- Optimized: 12/15 Good answers (80%).

### Manual Evaluation
All 15 baseline and optimized answers were manually reviewed against the expected answer criteria.

- Baseline: 14/15 Good answers (93.33%).
- Optimized: 12/15 Good answers (80%).

The manual evaluation results matched the automated evaluation scores.

### Performance Improvements
- Average latency decreased from 4.21 seconds to 1.99 seconds.
- Estimated cost per 1000 questions decreased from $0.495027 to $0.173693.
- Input token usage decreased by approximately 79.2%.
- The optimized system improved efficiency but had lower answer quality.
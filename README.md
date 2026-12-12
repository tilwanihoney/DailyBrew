## Performance Evaluation

The baseline and optimized DailyBrew RAG systems were evaluated using 15 test questions. The optimized system uses keyword-based retrieval to select relevant knowledge base documents before generating an answer.

Both automated evaluation using the Gemini LLM judge and manual evaluation were performed on the same 15 test questions. The manually reviewed answer quality scores matched the automated evaluation results for both the baseline and optimized systems.

DailyBrew also includes a JSON-driven Flask product page with date-based offer configuration and an AI-powered customer support chatbot using a RAG-based architecture.

### Performance Metrics

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average Input Tokens | 1256.2 | 261.2 |
| Average Output Tokens | 47.27 | 38.13 |
| Average Latency | 4.21 seconds | 1.99 seconds |
| Estimated Cost per 1000 Questions | $0.495027 | $0.173693 |
| Good Answers | 14/15 (93.33%) | 12/15 (80%) |

### Observations

- Input token usage decreased by approximately 79.2%.
- Average response latency decreased by approximately 52.7%.
- Estimated API cost decreased by approximately 64.9%.
- Answer quality decreased from 93.33% to 80%.
- The optimized system improves efficiency but introduces a trade-off in answer quality.

### Conclusion

The optimized DailyBrew system demonstrates improvements in token efficiency, response time, and estimated API cost. However, the evaluation indicates that retrieval optimization needs further refinement to maintain answer accuracy. Future improvements may include better keyword matching, document ranking, and retrieval evaluation.

## Project Setup and Running Instructions

### Prerequisites
- Python 3.10 or higher
- pip
- Gemini API key

### 1. Clone or Download the Project
Download the DailyBrew project and open the project folder.

### 2. Install Dependencies

Open a terminal inside the project directory and run:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Do not share or commit your API key.

### 4. Run the Flask Product Page

```bash
python app.py
```

Open the following URL in your browser:

http://127.0.0.1:5000

### 5. Run the RAG Evaluation

Run the baseline system:

```bash
python baseline.py
```

Run the optimized system:

```bash
python optimized.py
```

Run the evaluation scripts:

```bash
python evaluate_answers.py
python compare_results.py
```

### Execution Time
The project setup and execution are designed to be completed in under 5 minutes, assuming Python and the required API configuration are available.

## Ask DailyBrew AI — Website and RAG Integration

The DailyBrew product website includes an AI-powered customer question-answering feature called **Ask DailyBrew AI**.

Customers can enter questions about product ingredients, benefits, serving instructions, storage, and other available product information. The website is connected to the existing optimized RAG system.

### Workflow

1. The customer enters a question through the product website.
2. Flask receives the question through the `/ask` API endpoint.
3. The optimized RAG system retrieves relevant documents from the `kb/` knowledge base.
4. Gemini generates an answer using the retrieved information.
5. The answer is displayed on the website without a page reload.

### Technologies Used

- Flask — backend API
- HTML, CSS, JavaScript — frontend interface
- Python — RAG processing
- Gemini API — answer generation
- JSON — product data management

### How to Use

Start the Flask application:

```bash
python app.py
```

Open the website:

http://127.0.0.1:5000

Scroll to the **Ask DailyBrew AI** section, enter a question, and click **Ask Question**.

The system retrieves relevant knowledge base information and displays the generated answer.


## Next Week Plan

- Improve keyword-based retrieval accuracy.
- Enhance document ranking.
- Add more evaluation questions.
- Improve answer quality while reducing API cost and latency.
- Enhance the product page UI and user experience.
- Improve the optimized RAG system's answer quality to match or exceed the baseline.
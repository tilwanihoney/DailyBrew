import json
from pathlib import Path
from datetime import date

from flask import Flask, render_template_string, request, jsonify

# Import your existing Part B optimized RAG system
from optimized import answer, load_kb

app = Flask(__name__)

BASE_DIR = Path(__file__).parent


# ---------------- LOAD JSON DATA ----------------

def load_json(filename):
    file_path = BASE_DIR / "data" / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


products = [
    load_json("classic_cold_brew.json"),
    load_json("hazelnut_cold_brew.json")
]

offer_config = load_json("offer_config.json")

# Load knowledge base for Part B
documents = load_kb()


# ---------------- WEBSITE DESIGN ----------------

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>DailyBrew | Premium Cold Brew Coffee</title>

    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f8f5ef;
            color: #302016;
            line-height: 1.6;
        }

        header {
            background: #2d1b12;
            color: white;
            padding: 22px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
        }

        .logo {
            font-size: 30px;
            font-weight: bold;
            letter-spacing: 1px;
        }

        .logo span {
            color: #d7a86e;
        }

        header p {
            color: #e8d9c9;
            font-size: 14px;
        }

        .hero {
            background: linear-gradient(135deg, #3b2417, #6b4228);
            color: white;
            padding: 65px 8%;
            text-align: center;
        }

        .hero h1 {
            font-size: 42px;
            margin-bottom: 15px;
        }

        .hero p {
            max-width: 650px;
            margin: auto;
            color: #ead9c7;
            font-size: 17px;
        }

        .offer {
            background: #e9bd75;
            color: #382315;
            text-align: center;
            padding: 15px;
        }

        .offer h2 {
            font-size: 22px;
        }

        .container {
            max-width: 1100px;
            margin: auto;
            padding: 45px 20px;
        }

        .section-title {
            text-align: center;
            margin-bottom: 30px;
        }

        .section-title h2 {
            font-size: 30px;
            color: #3b2417;
        }

        .section-title p {
            color: #78685b;
            margin-top: 8px;
        }

        .products {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 25px;
        }

        .product {
            background: white;
            border-radius: 18px;
            padding: 25px;
            box-shadow: 0 5px 20px rgba(59, 36, 23, 0.08);
            border: 1px solid #eee4d9;
        }

        .product-image {
            background: linear-gradient(135deg, #ead9c5, #f7eee3);
            height: 210px;
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 85px;
            margin-bottom: 20px;
        }

        .product h2 {
            color: #3b2417;
            font-size: 24px;
        }

        .subtitle {
            color: #877363;
            margin-bottom: 12px;
        }

        .description {
            color: #655448;
            margin-bottom: 15px;
        }

        .price {
            color: #277443;
            font-size: 28px;
            font-weight: bold;
        }

        .mrp {
            color: #8b8178;
            text-decoration: line-through;
            margin-left: 8px;
        }

        .discount {
            color: #c0392b;
            font-weight: bold;
            margin-left: 8px;
        }

        .buy-button {
            display: block;
            width: 100%;
            padding: 13px;
            border: none;
            border-radius: 9px;
            background: #3b2417;
            color: white;
            font-size: 16px;
            font-weight: bold;
            margin: 18px 0;
            cursor: pointer;
        }

        .buy-button:hover {
            background: #68432b;
        }

        h3 {
            color: #3b2417;
            margin: 22px 0 10px;
        }

        ul, ol {
            padding-left: 22px;
        }

        li {
            margin-bottom: 7px;
            color: #655448;
        }

        .faq {
            border-top: 1px solid #eee5dc;
            padding: 12px 0;
        }

        .faq strong {
            color: #3b2417;
        }

        .faq p {
            color: #746456;
            margin-top: 5px;
        }

        .review {
            background: #faf4ec;
            padding: 14px;
            border-radius: 10px;
            margin-bottom: 10px;
        }

        .review strong {
            color: #3b2417;
        }

        /* AI QUESTION SECTION */

        .ai-section {
            background: #2d1b12;
            color: white;
            border-radius: 20px;
            padding: 35px;
            margin-top: 55px;
            box-shadow: 0 8px 25px rgba(45, 27, 18, 0.15);
        }

        .ai-section h2 {
            color: #f0c58a;
            font-size: 28px;
            margin-bottom: 10px;
        }

        .ai-description {
            color: #e1d0bf;
            margin-bottom: 20px;
        }

        .ai-input {
            width: 100%;
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #b69a80;
            font-size: 16px;
            resize: vertical;
            min-height: 100px;
            background: #fffaf4;
            color: #302016;
        }

        .ask-button {
            background: #e9bd75;
            color: #382315;
            border: none;
            padding: 13px 25px;
            border-radius: 9px;
            font-weight: bold;
            font-size: 16px;
            cursor: pointer;
            margin-top: 15px;
        }

        .ask-button:hover {
            background: #f3d49e;
        }

        .ask-button:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        .answer-box {
            display: none;
            margin-top: 22px;
            background: #fffaf4;
            color: #302016;
            padding: 20px;
            border-radius: 12px;
            white-space: pre-wrap;
        }

        .answer-box h3 {
            margin-top: 0;
            color: #277443;
        }

        .status {
            color: #e9bd75;
            margin-top: 12px;
            font-size: 14px;
        }

        .ai-note {
            font-size: 12px;
            color: #c8b6a4;
            margin-top: 15px;
        }

        footer {
            background: #2d1b12;
            color: #e8d9c9;
            text-align: center;
            padding: 25px;
            margin-top: 45px;
        }

        @media (max-width: 700px) {
            header {
                padding: 18px 5%;
                flex-direction: column;
                text-align: center;
            }

            .hero {
                padding: 45px 6%;
            }

            .hero h1 {
                font-size: 30px;
            }

           .products {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 25px;
    align-items: stretch;
}

.product {
    background: white;
    border-radius: 18px;
    padding: 25px;
    box-shadow: 0 5px 20px rgba(59, 36, 23, 0.08);
    border: 1px solid #eee4d9;

    height: 100%;
    display: flex;
    flex-direction: column;
}

            .product-image {
                height: 180px;
            }

            .ai-section {
                padding: 22px;
            }

            .ai-section h2 {
                font-size: 24px;
            }

            .price {
                font-size: 24px;
            }
        }
    </style>
</head>

<body>

<header>
    <div class="logo">Daily<span>Brew</span></div>
    <p>Your daily dose of refreshing coffee ☕</p>
</header>

<section class="hero">
    <h1>Discover Your Perfect Cold Brew</h1>
    <p>
        Smooth, refreshing and crafted for your coffee moments.
        Explore our cold brew collection and find your favorite flavor.
    </p>
</section>

{% if offer_active %}
<section class="offer">
    <h2>{{ offer.title }}</h2>
    <p>{{ offer.message }}</p>
</section>
{% endif %}

<div class="container">

    <div class="section-title">
        <h2>Our Coffee Collection</h2>
        <p>Discover the refreshing taste of DailyBrew</p>
    </div>

    <div class="products">

        {% for product in products %}

        <section class="product">

            <div class="product-image">☕</div>

            <h2>{{ product.name }}</h2>

            <p class="subtitle">
                {{ product.size if product.size else product.subtitle }}
            </p>

            <p class="description">
                {{ product.description if product.description else "" }}
            </p>

            <p>
                <span class="price">₹{{ product.price }}</span>

                <span class="mrp">₹{{ product.mrp }}</span>

                {% if product.mrp > 0 %}
                <span class="discount">
                    {{ ((product.mrp - product.price) / product.mrp * 100)|round|int }}% OFF
                </span>
                {% endif %}
            </p>

            <button class="buy-button"
                    onclick="alert('Thank you for your interest!')">
                Buy Now
            </button>

            <h3>Benefits</h3>

            <ul>
                {% for benefit in product.benefits %}
                <li>{{ benefit }}</li>
                {% endfor %}
            </ul>

            <h3>Ingredients</h3>

            <p>
                {% if product.ingredients is string %}
                    {{ product.ingredients }}
                {% else %}
                    {{ product.ingredients | join(", ") }}
                {% endif %}
            </p>

            <h3>Serving Instructions</h3>

            <ol>
                {% if product.serving is string %}
                    <li>{{ product.serving }}</li>
                {% else %}
                    {% for instruction in product.serving %}
                    <li>{{ instruction }}</li>
                    {% endfor %}
                {% endif %}
            </ol>

            <h3>Frequently Asked Questions</h3>

            {% for faq in product.faqs %}
            <div class="faq">
                <strong>{{ faq.question }}</strong>
                <p>{{ faq.answer }}</p>
            </div>
            {% endfor %}

            <h3>Customer Reviews</h3>

            {% for review in product.reviews %}
            <div class="review">
                <strong>{{ review.name }}</strong>
                <p>⭐ {{ review.rating }}/5</p>
                <p>{{ review.comment }}</p>
            </div>
            {% endfor %}

        </section>

        {% endfor %}

    </div>


    <!-- PART B: RAG QUESTION ANSWERING -->

    <section class="ai-section">

        <h2>🤎 Ask DailyBrew AI</h2>

        <p class="ai-description">
            Have a question about our coffee?
            Ask about ingredients, benefits, serving instructions,
            storage or product information.
        </p>

        <textarea
            id="question"
            class="ai-input"
            placeholder="Example: What are the ingredients in Classic Cold Brew?"
        ></textarea>

        <button
            id="askButton"
            class="ask-button"
            onclick="askQuestion()">
            Ask Question
        </button>

        <p id="status" class="status"></p>

        <div id="answerBox" class="answer-box">
            <h3>🤖 Brew Buddy's Answer</h3>
            <p id="answerText"></p>
        </div>

        <p class="ai-note">
            Powered by DailyBrew's Retrieval-Augmented Generation (RAG) system.
            Answers are based on the available knowledge base.
        </p>

    </section>

</div>


<footer>
    <p>© 2026 DailyBrew. All rights reserved.</p>
    <p>Crafted for your perfect coffee moments ☕</p>
</footer>


<script>

async function askQuestion() {

    const questionInput = document.getElementById("question");
    const askButton = document.getElementById("askButton");
    const status = document.getElementById("status");
    const answerBox = document.getElementById("answerBox");
    const answerText = document.getElementById("answerText");

    const question = questionInput.value.trim();

    if (question === "") {
        status.textContent = "Please enter your question.";
        answerBox.style.display = "none";
        return;
    }

    askButton.disabled = true;
    askButton.textContent = "Thinking...";
    status.textContent = "Brew Buddy is searching the knowledge base...";
    answerBox.style.display = "none";

    try {

        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        answerText.textContent = data.answer;
        answerBox.style.display = "block";

        status.textContent = "Answer generated successfully!";

    } catch (error) {

        status.textContent = "Error: " + error.message;

    } finally {

        askButton.disabled = false;
        askButton.textContent = "Ask Question";

    }
}

</script>

</body>
</html>
"""


# ---------------- PART A: HOME PAGE ----------------

@app.route("/")
def home():

    today = date.today()

    start_date = date.fromisoformat(offer_config["start_date"])
    end_date = date.fromisoformat(offer_config["end_date"])

    offer_active = start_date <= today <= end_date

    return render_template_string(
        HTML_TEMPLATE,
        products=products,
        offer=offer_config,
        offer_active=offer_active
    )


# ---------------- PART B: AI QUESTION API ----------------

@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    try:

        # Call the existing optimized RAG system
        result = answer(question, documents)

        return jsonify({
            "question": result["question"],
            "answer": result["answer"],
            "latency_seconds": result["latency_seconds"]
        })

    except Exception as e:

        app.logger.exception("Error while answering question")

        return jsonify({
            "error": "Unable to generate an answer. Please check your Gemini API key and try again."
        }), 500


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)
"""
Simple FAQ Chatbot — NO API key required
Pure rule-based / keyword-matching NLP chatbot.
NLP pipeline: tokenize → clean → stopword removal → keyword match against FAQ database.
"""

import string

# ── NLP Preprocessing ─────────────────────────────────────────────────────────

STOPWORDS = {
    "a", "an", "the", "is", "it", "in", "on", "at", "to", "for", "of", "and", "or", "but",
    "not", "with", "this", "that", "are", "was", "were", "be", "been", "have", "has",
    "had", "do", "does", "did", "will", "would", "could", "should", "can", "my", "your",
    "i", "me", "we", "you", "he", "she", "they", "what", "how", "when", "where", "why",
    "which", "who", "whom", "there", "their", "its", "if", "so", "as", "by", "from", "about",
}


def preprocess(text: str) -> dict:
    """
    NLP preprocessing pipeline:
    1. Lowercase
    2. Remove punctuation
    3. Tokenize (split on whitespace)
    4. Remove stopwords
    """
    lowered = text.lower()
    no_punct = lowered.translate(str.maketrans("", "", string.punctuation))
    tokens = no_punct.split()
    filtered = [t for t in tokens if t not in STOPWORDS and len(t) > 1]
    return {
        "original": text,
        "tokens": tokens,
        "filtered": filtered,
        "clean": " ".join(filtered),
    }


# ── FAQ Knowledge Base ─────────────────────────────────────────────────────────
# Each entry has a list of keywords/phrases that should trigger it, and an answer.
# Add/edit entries here to customize the chatbot for your own use case.

FAQS = [
    {
        "keywords": ["return", "refund", "exchange", "policy"],
        "answer": "Our return policy allows returns within 30 days of purchase, as long as the item "
                  "is unused and in its original packaging. Refunds are processed within 5-7 business "
                  "days after we receive the item.",
    },
    {
        "keywords": ["payment", "pay", "card", "credit", "debit", "paypal", "upi"],
        "answer": "We accept all major credit/debit cards, PayPal, UPI, and net banking. All payments "
                  "are processed securely through an encrypted checkout.",
    },
    {
        "keywords": ["shipping", "delivery", "deliver", "ship", "arrive"],
        "answer": "Standard shipping takes 3-5 business days, while express shipping takes 1-2 business "
                  "days. You'll receive a tracking number by email once your order ships.",
    },
    {
        "keywords": ["track", "tracking", "order status", "where", "status"],
        "answer": "You can track your order by entering your order ID on our Track Order page, or by "
                  "clicking the tracking link sent to your email after shipment.",
    },
    {
        "keywords": ["cancel", "change", "modify", "edit order"],
        "answer": "You can cancel or modify your order within 1 hour of placing it by going to 'My "
                  "Orders' in your account. After that window, the order may already be processing.",
    },
    {
        "keywords": ["international", "worldwide", "abroad", "overseas", "country"],
        "answer": "Yes, we ship to over 50 countries worldwide. International shipping typically takes "
                  "7-14 business days depending on your location, and customs fees may apply.",
    },
    {
        "keywords": ["contact", "support", "help", "email", "phone", "reach"],
        "answer": "You can reach our support team via email at support@example.com or call us at "
                  "1-800-555-0100, Monday to Friday, 9am-6pm.",
    },
    {
        "keywords": ["account", "sign up", "register", "login", "password"],
        "answer": "You can create an account by clicking 'Sign Up' at the top of the page. If you "
                  "forgot your password, use the 'Forgot Password' link on the login screen to reset it.",
    },
    {
        "keywords": ["warranty", "guarantee", "broken", "defective", "damage"],
        "answer": "All products come with a 1-year manufacturer warranty covering defects. If an item "
                  "arrives damaged, contact support within 48 hours for a free replacement.",
    },
    {
        "keywords": ["discount", "coupon", "promo", "offer", "sale"],
        "answer": "Sign up for our newsletter to get a 10% discount on your first order. We also run "
                  "seasonal sales — check our Offers page for current promo codes.",
    },
]

GREETINGS = {"hi", "hello", "hey", "hii", "helo", "yo", "sup"}
THANKS = {"thanks", "thank", "thx", "ty"}
BYE = {"bye", "goodbye", "exit", "quit", "see you"}

FALLBACK_ANSWER = (
    "I'm not sure about that one. I can help with questions about returns, payments, shipping, "
    "order tracking, cancellations, international shipping, contacting support, accounts, "
    "warranty, or discounts. Could you rephrase your question?"
)


def get_answer(user_question: str) -> str:
    """Match the user's question against the FAQ keyword database and return the best answer."""
    nlp = preprocess(user_question)
    token_set = set(nlp["filtered"]) | set(nlp["tokens"])

    # greetings / thanks / bye shortcuts
    if token_set & GREETINGS:
        return "Hello! 👋 Ask me anything about orders, shipping, payments, returns, or your account."
    if token_set & THANKS:
        return "You're welcome! Let me know if you have any other questions."
    if token_set & BYE:
        return "Goodbye! Have a great day. 👋"

    best_score = 0
    best_answer = None
    for faq in FAQS:
        score = 0
        for kw in faq["keywords"]:
            kw_tokens = kw.split()
            if len(kw_tokens) == 1:
                if kw in token_set:
                    score += 1
            else:
                # multi-word phrase match against the cleaned/raw text
                if kw in nlp["clean"] or kw in user_question.lower():
                    score += 2
        if score > best_score:
            best_score = score
            best_answer = faq["answer"]

    if best_score == 0:
        return FALLBACK_ANSWER
    return best_answer


# ── Flask Web Server ───────────────────────────────────────────────────────────

def create_app():
    try:
        from flask import Flask, request, jsonify, send_from_directory
        from flask_cors import CORS
    except ImportError:
        import subprocess, sys
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flask", "flask-cors", "-q"])
        from flask import Flask, request, jsonify, send_from_directory
        from flask_cors import CORS

    app = Flask(__name__, static_folder="static")
    CORS(app)

    @app.route("/")
    def index():
        return send_from_directory("static", "index.html")

    @app.route("/api/chat", methods=["POST"])
    def chat():
        data = request.get_json(force=True)
        user_msg = data.get("message", "").strip()

        if not user_msg:
            return jsonify({"error": "Empty message"}), 400

        nlp = preprocess(user_msg)
        answer = get_answer(user_msg)

        return jsonify({
            "answer": answer,
            "nlp": {
                "original": user_msg,
                "tokens": nlp["tokens"],
                "filtered": nlp["filtered"],
                "clean": nlp["clean"],
            }
        })

    @app.route("/api/reset", methods=["POST"])
    def reset():
        # No server-side session state to clear in this simple version.
        return jsonify({"status": "reset"})

    return app


# ── CLI mode ───────────────────────────────────────────────────────────────────

def cli_mode():
    print("\n🤖  Simple FAQ Chatbot (no API key needed) — type 'quit' to exit\n" + "─" * 60)
    while True:
        user = input("You: ").strip()
        if user.lower() in ("quit", "exit", "bye"):
            print("Bot: Goodbye! 👋")
            break
        if not user:
            continue
        nlp = preprocess(user)
        print(f"[NLP] tokens  : {nlp['tokens']}")
        print(f"[NLP] filtered: {nlp['filtered']}")
        answer = get_answer(user)
        print(f"Bot: {answer}\n")


if __name__ == "__main__":
    import sys
    if "--cli" in sys.argv:
        cli_mode()
    else:
        app = create_app()
        print("\n✅  Simple FAQ Chatbot (no API key needed) → http://127.0.0.1:5000\n")
        app.run(debug=False, port=5000)
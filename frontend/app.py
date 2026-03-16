from flask import Flask, render_template, request
from search.search_engine import SearchEngine
from utils.ai_answer import AIAnswer
import json

app = Flask(__name__)

# initialize systems FIRST
search_engine = SearchEngine()
ai = AIAnswer()

# load crawled pages
with open("data/crawled_pages.json", "r", encoding="utf-8") as f:
    pages = json.load(f)


@app.route("/", methods=["GET", "POST"])
def home():

    results = []
    query = ""
    answer = None

    if request.method == "POST":

        query = request.form["query"]

        # generate AI answer
        answer = ai.answer(query)

        ranked_results = search_engine.search(query)

        for doc_id, score in ranked_results:

            doc_id = int(doc_id)

            url = pages[doc_id]["url"]
            snippet = pages[doc_id]["content"][:200]

            results.append({
                "url": url,
                "snippet": snippet,
                "score": round(score, 3)
            })

    return render_template(
        "index.html",
        results=results,
        query=query,
        answer=answer
    )


if __name__ == "__main__":
    app.run(debug=True)
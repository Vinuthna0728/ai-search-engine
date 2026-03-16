import json
from processor.text_processor import TextProcessor
from ranking.tfidf_ranker import TFIDFRanker


class SearchEngine:

    def __init__(self):

        with open("data/index.json", "r", encoding="utf-8") as f:
            self.index = json.load(f)

        self.processor = TextProcessor()
        self.ranker = TFIDFRanker()

    def search(self, query):

        tokens = self.processor.process_text(query)

        ranked_results = self.ranker.rank(tokens)

        return ranked_results
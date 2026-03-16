import math
import json


class TFIDFRanker:

    def __init__(self, index_file="data/index.json"):
        
        with open(index_file, "r", encoding="utf-8") as f:
            self.index = json.load(f)

        self.total_docs = self.get_total_documents()

    def get_total_documents(self):

        doc_ids = set()

        for word in self.index:
            doc_ids.update(self.index[word].keys())

        return len(doc_ids)

    def rank(self, query_tokens):

        scores = {}

        for token in query_tokens:

            if token not in self.index:
                continue

            docs = self.index[token]

            df = len(docs)

            idf = math.log((self.total_docs + 1) / (df + 1))

            for doc_id, tf in docs.items():

                score = tf * idf

                if doc_id not in scores:
                    scores[doc_id] = 0

                scores[doc_id] += score

        ranked_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        return ranked_results
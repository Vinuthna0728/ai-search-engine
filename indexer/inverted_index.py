import json
from collections import defaultdict


class InvertedIndex:

    def __init__(self):
        self.index = defaultdict(dict)

    def build_index(self, input_file="data/processed_pages.json"):

        with open(input_file, "r", encoding="utf-8") as f:
            documents = json.load(f)

        for doc_id, doc in enumerate(documents):

            tokens = doc["tokens"]

            for token in tokens:

                if doc_id not in self.index[token]:
                    self.index[token][doc_id] = 0

                self.index[token][doc_id] += 1

        print("Index built successfully")

    def save_index(self, output_file="data/index.json"):

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(self.index, f, indent=2)

        print("Index saved to", output_file)
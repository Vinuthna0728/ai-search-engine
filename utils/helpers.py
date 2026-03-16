import json


class QuerySuggester:

    def __init__(self, index_file="data/index.json"):

        with open(index_file, "r", encoding="utf-8") as f:
            index = json.load(f)

        self.vocabulary = list(index.keys())

    def suggest(self, prefix, limit=5):

        prefix = prefix.lower()

        suggestions = []

        for word in self.vocabulary:
            if word.startswith(prefix):
                suggestions.append(word)

        return suggestions[:limit]
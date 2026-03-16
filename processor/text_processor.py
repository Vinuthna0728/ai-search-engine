import json
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer


nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
class TextProcessor:

    def __init__(self):

        self.stop_words = set(stopwords.words("english"))
        self.lemmatizer = WordNetLemmatizer()

    def process_text(self, text):

        text = text.lower()

        tokens = word_tokenize(text)

        tokens = [
            self.lemmatizer.lemmatize(word)
            for word in tokens
            if word.isalpha() and word not in self.stop_words
        ]

        return tokens


    def process_documents(self, input_file="data/crawled_pages.json",
                          output_file="data/processed_pages.json"):

        with open(input_file, "r", encoding="utf-8") as f:
            pages = json.load(f)

        processed = []

        for page in pages:

            tokens = self.process_text(page["content"])

            processed.append({
                "url": page["url"],
                "tokens": tokens
            })

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(processed, f, indent=2)

        print("Processed pages saved to", output_file)
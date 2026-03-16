from crawler.crawler import WebCrawler
from processor.text_processor import TextProcessor
from indexer.inverted_index import InvertedIndex
from search.search_engine import SearchEngine
from utils.helpers import QuerySuggester
from search.semantic_search import SemanticSearch

# Seed URLs
seed_urls = [
"https://en.wikipedia.org/wiki/Computer_science",
"https://en.wikipedia.org/wiki/Artificial_intelligence",
"https://en.wikipedia.org/wiki/Machine_learning",
"https://en.wikipedia.org/wiki/Data_structure",
"https://en.wikipedia.org/wiki/Algorithm",
"https://en.wikipedia.org/wiki/Operating_system",
"https://en.wikipedia.org/wiki/Computer_network",
"https://en.wikipedia.org/wiki/Python_(programming_language)",
"https://en.wikipedia.org/wiki/Database",
"https://en.wikipedia.org/wiki/Software_engineering"
]

# 1️⃣ Crawl webpages
crawler = WebCrawler(seed_urls, max_pages=300)
pages = crawler.crawl()
crawler.save_pages()

# 2️⃣ Process text
processor = TextProcessor()
processor.process_documents()

# 3️⃣ Build inverted index
index = InvertedIndex()
index.build_index()
index.save_index()

# 4️⃣ Search
# 4️⃣ Search
search_engine = SearchEngine()

query = "machine learning"

results = search_engine.search(query)

print("\nQuery:", query)
print("Ranked Results:")

for doc, score in results:
    print("Doc:", doc, "Score:", score)


# Query suggestions
suggester = QuerySuggester()

prefix = "ma"

suggestions = suggester.suggest(prefix)

print("\nSuggestions for:", prefix)

for s in suggestions:
    print(s)


# Semantic search
print("\n--- Semantic Search ---")

semantic = SemanticSearch()

results = semantic.search("machine learning")

print(results)
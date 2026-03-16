from sentence_transformers import SentenceTransformer, util
import json


class SemanticSearch:

    def __init__(self):

        # Load embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        # Load crawled documents
        with open("data/crawled_pages.json", "r", encoding="utf-8") as f:
            pages = json.load(f)

        self.documents = [page["content"] for page in pages]

        # Convert documents into embeddings
        self.embeddings = self.model.encode(self.documents, convert_to_tensor=True)

    def search(self, query, top_k=3):

        # Convert query into embedding
        query_embedding = self.model.encode(query, convert_to_tensor=True)

        # Compute similarity
        scores = util.cos_sim(query_embedding, self.embeddings)[0]

        results = scores.topk(top_k)

        return results
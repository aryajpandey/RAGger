import pickle
from sentence_transformers import SentenceTransformer

class VectorDB:
    def __init__(self, db_path):
        self.db_path = db_path
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.embeddings = []
        self.documents = []
        self.load()

    def add_embedding(self, text):
        embedding = self.model.encode([text])[0]
        self.embeddings.append(embedding)
        self.documents.append(text)
        self.save()

    def search(self, query, top_k=5):
        if not self.embeddings:
            return []
        
        query_embedding = self.model.encode([query])[0]
        
        similarities = self.model.util.pytorch_cos_sim(query_embedding, self.embeddings)[0]
        
        top_results = sorted(zip(self.documents, similarities), key=lambda x: x[1], reverse=True)
        
        return top_results[:top_k]

    def save(self):
        with open(self.db_path, "wb") as f:
            pickle.dump((self.embeddings, self.documents), f)

    def load(self):
        try:
            with open(self.db_path, "rb") as f:
                self.embeddings, self.documents = pickle.load(f)
        except FileNotFoundError:
            pass

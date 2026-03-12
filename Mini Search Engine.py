import re
from collections import defaultdict

class MiniSearchEngine:
    def __init__(self):
        self.documents = {}
        self.index = defaultdict(set)

    # Add document
    def add_document(self, doc_id, text):
        self.documents[doc_id] = text
        words = self._tokenize(text)

        for word in words:
            self.index[word].add(doc_id)

    # Simple tokenizer
    def _tokenize(self, text):
        text = text.lower()
        return re.findall(r'\b\w+\b', text)

    # Search
    def search(self, query):
        words = self._tokenize(query)
        if not words:
            return []

        result_sets = []
        for word in words:
            result_sets.append(self.index.get(word, set()))

        # AND search (common docs)
        results = set.intersection(*result_sets) if result_sets else set()

        return list(results)
    
if __name__ == "__main__":
    engine = MiniSearchEngine()

    engine.add_document(1, "Python is powerful and easy to learn")
    engine.add_document(2, "Java is powerful language")
    engine.add_document(3, "Python and Java are popular")

    print(engine.search("python"))
    print(engine.search("powerful"))
    print(engine.search("python powerful"))
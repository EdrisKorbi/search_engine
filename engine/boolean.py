from .preprocessing import preprocess


class BooleanEngine:
    def __init__(self, documents):
        self.documents = documents
        self.index = {}  # term -> set of document ids
        for doc_id, doc in enumerate(documents):
            for term in preprocess(doc["title"] + " " + doc["content"]):
                self.index.setdefault(term, set()).add(doc_id)

    def search(self, query, operator="AND"):
        terms = preprocess(query)
        if not terms:
            return []
        sets = [self.index.get(t, set()) for t in terms]
        if operator == "AND":
            result = set.intersection(*sets)
        else:
            result = set.union(*sets)
        return [self.documents[i] for i in sorted(result)]
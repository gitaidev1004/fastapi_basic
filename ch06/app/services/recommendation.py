import os, joblib, numpy as np
from typing import List, Dict
from pathlib import Path

# For simplicity this service returns serializable dicts (not DataFrames)
class RecommendationService:
    def __init__(self):
        self.svd_model = None
        self.tfidf_vectorizer = None
        self.cosine_sim = None
        # load minimal demo data
        self.products = self._load_products()
        self.logs = []

    def _load_products(self):
        # demo product list
        return [
            {"id":1, "name":"Smartphone X", "description":"latest smartphone with 5G", "price":799000, "image_url":""},
            {"id":2, "name":"Wireless Earbuds Z", "description":"noise cancelling earbuds", "price":129000, "image_url":""},
            {"id":3, "name":"Laptop Pro", "description":"lightweight laptop with long battery", "price":1599000, "image_url":""},
            {"id":4, "name":"Smartwatch S", "description":"fitness tracking smartwatch", "price":299000, "image_url":""}
        ]

    def load_models(self):
        # attempt to load precomputed models if available, otherwise create simple placeholders
        model_dir = Path("models")
        if (model_dir / "svd_model.pkl").exists():
            try:
                self.svd_model = joblib.load(model_dir / "svd_model.pkl")
            except Exception:
                self.svd_model = None
        else:
            self.svd_model = None

        if (model_dir / "tfidf_vectorizer.pkl").exists():
            try:
                self.tfidf_vectorizer = joblib.load(model_dir / "tfidf_vectorizer.pkl")
            except Exception:
                self.tfidf_vectorizer = None
        else:
            self.tfidf_vectorizer = None

        # simple cosine similarity demo (identity-ish)
        n = len(self.products)
        self.cosine_sim = np.eye(n)

    def load_model(self, path):
        # admin triggered model load (very simplified)
        if path.endswith(".pkl") or path.endswith(".joblib"):
            try:
                obj = joblib.load(path)
                # naive: decide type
                if hasattr(obj, "predict"):
                    self.svd_model = obj
                else:
                    self.tfidf_vectorizer = obj
            except Exception as e:
                raise e

    def recommend_content(self, user_id:int, top_n:int=5):
        # return top_n products based on cosine_sim (demo)
        sim = self.cosine_sim.sum(axis=0)
        idxs = np.argsort(sim)[-top_n:][::-1]
        return [self.products[i] for i in idxs]

    def recommend_collaborative(self, user_id:int, top_n:int=5):
        # if svd present, use predict; else fallback to simple ranking
        if self.svd_model:
            scores = []
            for p in self.products:
                try:
                    pred = self.svd_model.predict(user_id, p["id"])
                    score = getattr(pred, "est", pred)
                except Exception:
                    score = 0
                scores.append((p, score))
            scores.sort(key=lambda x: x[1], reverse=True)
            return [p for p, _ in scores[:top_n]]
        else:
            # fallback: return products ordered by id
            return self.products[:top_n]

    def recommend_hybrid(self, user_id:int, top_n:int=5, alpha:float=0.5):
        content = self.recommend_content(user_id, top_n=50)
        collab = self.recommend_collaborative(user_id, top_n=50)
        # simple scoring: assign ranks
        scores = {p["id"]:0.0 for p in self.products}
        for i,p in enumerate(content):
            scores[p["id"]] += alpha*(len(content)-i)
        for i,p in enumerate(collab):
            scores[p["id"]] += (1-alpha)*(len(collab)-i)
        sorted_ids = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        top_ids = [pid for pid,_ in sorted_ids[:top_n]]
        id2p = {p["id"]:p for p in self.products}
        return [id2p[i] for i in top_ids]

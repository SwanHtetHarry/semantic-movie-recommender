from difflib import get_close_matches
from pathlib import Path

import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "movies.csv"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class MovieRecommender:
    """Semantic recommendation model using pretrained sentence embeddings."""

    def __init__(self, data_path: Path = DATA_PATH):
        self.movies = pd.read_csv(data_path)
        self.movies["combined_text"] = (
            self.movies["title"].fillna("")
            + " "
            + self.movies["genres"].fillna("")
            + " "
            + self.movies["description"].fillna("")
        )
        try:
            self.model = SentenceTransformer(MODEL_NAME, local_files_only=True)
        except OSError:
            self.model = SentenceTransformer(MODEL_NAME)
        self.movie_vectors = self.model.encode(
            self.movies["combined_text"].tolist(),
            normalize_embeddings=True,
            show_progress_bar=False,
        )

    def recommend(self, preferences: dict[str, str], top_k: int = 5) -> list[dict]:
        query_parts = [value for value in preferences.values() if value]
        entered_title = preferences.get("movie_title", "").strip()
        matched_index = None
        if entered_title:
            close_matches = get_close_matches(
                entered_title,
                self.movies["title"].tolist(),
                n=1,
                cutoff=0.65,
            )
            if close_matches:
                matched_index = self.movies.index[
                    self.movies["title"] == close_matches[0]
                ][0]
                query_parts.append(self.movies.iloc[matched_index]["combined_text"])

        query = " ".join(query_parts).strip()
        if not query:
            return []

        query_vector = self.model.encode(
            query,
            normalize_embeddings=True,
            show_progress_bar=False,
        )
        scores = np.dot(self.movie_vectors, query_vector)
        if matched_index is not None:
            scores[matched_index] = 1.0
        ranked_indexes = scores.argsort()[::-1]
        recommendations = []
        for index in ranked_indexes:
            movie = self.movies.iloc[index]
            recommendations.append(
                {
                    "title": movie["title"],
                    "genres": movie["genres"],
                    "description": movie["description"],
                    "score": round(float(scores[index]), 3),
                }
            )
            if len(recommendations) == top_k:
                break
        return recommendations

    def titles(self) -> list[str]:
        return self.movies["title"].tolist()

    def genres(self) -> list[str]:
        genres = {
            genre
            for value in self.movies["genres"].dropna()
            for genre in value.split()
        }
        return sorted(genres)

    def embedding_dimensions(self) -> int:
        return self.model.get_sentence_embedding_dimension()

    def model_name(self) -> str:
        return MODEL_NAME

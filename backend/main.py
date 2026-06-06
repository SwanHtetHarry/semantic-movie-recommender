from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend.recommender import MovieRecommender


app = FastAPI(title="AI Movie Recommendation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = MovieRecommender()


class RecommendationRequest(BaseModel):
    query: str = Field("", description="Combined preference text from the frontend")
    movie_title: str = Field("", description="A movie title the user already likes")
    genre: str = Field("", description="Preferred movie genre")
    audience: str = Field("", description="Who will watch the movie")
    pace: str = Field("", description="Preferred story pacing")
    era: str = Field("", description="Preferred movie era")
    top_k: int = Field(5, ge=1, le=10, description="Number of recommendations to return")


@app.get("/")
def health_check() -> dict:
    return {
        "message": "AI Movie Recommendation API is running",
        "model": model.model_name(),
        "model_type": "Pretrained Sentence Transformer semantic embedding model",
        "embedding_dimensions": model.embedding_dimensions(),
    }


@app.get("/movies")
def get_movies() -> dict:
    return {"movies": model.titles()}


@app.get("/options")
def get_preference_options() -> dict:
    return {
        "genres": model.genres(),
        "audiences": [
            "Watching alone",
            "Family",
            "Friends",
            "Couple",
        ],
        "paces": [
            "Fast-paced action",
            "Balanced storytelling",
            "Slow and thoughtful",
        ],
        "eras": [
            "Any era",
            "Classic",
            "1990s",
            "2000s",
            "Modern",
        ],
    }


@app.post("/recommend")
def recommend_movies(request: RecommendationRequest) -> dict:
    preferences = {
        "query": request.query,
        "movie_title": request.movie_title,
        "genre": request.genre,
        "audience": request.audience,
        "pace": request.pace,
        "era": "" if request.era == "Any era" else request.era,
    }
    recommendations = model.recommend(preferences, request.top_k)
    if not recommendations:
        raise HTTPException(status_code=400, detail="Please select movie preferences.")

    return {
        "preferences": preferences,
        "recommendations": recommendations,
    }

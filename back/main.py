import json
import random
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

BASE_DIR = Path(__file__).parent
SONG_POOL = json.loads((BASE_DIR / "songs.json").read_text(encoding="utf-8"))
PLAYLIST_META = json.loads((BASE_DIR / "playlist_meta.json").read_text(encoding="utf-8"))


class RecommendRequest(BaseModel):
    mood: str
    genre: str
    activity: str


def get_recommendation(mood, genre, activity):
    pool = SONG_POOL.get(f"{mood}_{genre}", [])
    filtered = [s for s in pool if activity in s.get("activity", [])]
    if not filtered:
        return {"playlist_name": None, "description": None, "tracks": []}

    tracks = [s["title"] for s in random.sample(filtered, min(3, len(filtered)))]
    meta = PLAYLIST_META.get(f"{mood}_{genre}_{activity}")

    return {
        "playlist_name": meta["playlist_name"],
        "description": meta["description"],
        "tracks": tracks,
    }


@app.post("/recommend")
def recommend(req: RecommendRequest):
    return get_recommendation(req.mood, req.genre, req.activity)

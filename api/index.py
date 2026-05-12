import os
import json
import httpx
import re
import traceback
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from pathlib import Path

app = FastAPI()

# Use Pathlib for more robust path handling on Vercel
BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"

# Verify templates directory exists
if not TEMPLATES_DIR.exists():
    print(f"CRITICAL: Templates directory not found at {TEMPLATES_DIR}")

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

# Gensara API Config
GENSARA_API_KEY = "gk_live_Rc8Qwu9QB18lxARfioW4yS08qQInVLJhQTceHd-m00I"
GENSARA_PROMPT_ID = "0f28cd6c-fe6b-11f0-9b23-baae711029b4"
GENSARA_URL = "https://api.gensaralabs.com/api/chat"

# TMDB API Config
TMDB_API_KEY = "e50d260ac27322dcf12f1082041140f3"

class QueryRequest(BaseModel):
    query: str

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    try:
        return templates.TemplateResponse(request=request, name="index.html")
    except Exception as e:
        return HTMLResponse(content=f"<h1>Internal Server Error</h1><pre>{traceback.format_exc()}</pre>", status_code=500)

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "CINEVIEW API is running", "templates_dir": str(TEMPLATES_DIR)}

@app.get("/search", response_class=HTMLResponse)
async def read_search(request: Request):
    return templates.TemplateResponse(request=request, name="search.html")

@app.get("/movie", response_class=HTMLResponse)
async def read_movie(request: Request):
    return templates.TemplateResponse(request=request, name="movie.html")

@app.get("/watchlist", response_class=HTMLResponse)
async def read_watchlist(request: Request):
    return templates.TemplateResponse(request=request, name="watchlist.html")

@app.get("/profile", response_class=HTMLResponse)
async def read_profile(request: Request):
    return templates.TemplateResponse(request=request, name="profile.html")

TMDB_BASE = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p"

GENRE_IDS = {
    "Sci-Fi": 878,
    "Noir": 80,
    "Indie": 18,
    "Action": 28,
    "Comedy": 35,
    "Horror": 27,
}

async def tmdb_get(client: httpx.AsyncClient, path: str, params: dict = {}):
    params["api_key"] = TMDB_API_KEY
    resp = await client.get(f"{TMDB_BASE}{path}", params=params, timeout=10.0)
    resp.raise_for_status()
    return resp.json()

def movie_card(m: dict) -> dict:
    poster = f"{TMDB_IMAGE_BASE}/w500{m['poster_path']}" if m.get("poster_path") else ""
    backdrop = f"{TMDB_IMAGE_BASE}/w1280{m.get('backdrop_path','')}" if m.get("backdrop_path") else ""
    return {
        "id": m.get("id"),
        "title": m.get("title", "Untitled"),
        "poster": poster,
        "backdrop": backdrop,
        "rating": round(m.get("vote_average", 0), 1),
        "overview": m.get("overview", ""),
        "year": (m.get("release_date") or "")[:4],
        "genre_ids": m.get("genre_ids", []),
    }

@app.get("/api/featured")
async def get_featured():
    async with httpx.AsyncClient() as client:
        data = await tmdb_get(client, "/trending/movie/day")
        movie = data["results"][0]
        return movie_card(movie)

@app.get("/api/trending")
async def get_trending():
    async with httpx.AsyncClient() as client:
        data = await tmdb_get(client, "/trending/movie/week")
        return {"movies": [movie_card(m) for m in data["results"][:10]]}

@app.get("/api/genre/{genre_name}")
async def get_genre_movies(genre_name: str, page: int = 1):
    genre_id = GENRE_IDS.get(genre_name)
    if not genre_id:
        return {"movies": [], "page": 1, "total_pages": 1}
    async with httpx.AsyncClient() as client:
        data = await tmdb_get(client, "/discover/movie", {
            "with_genres": genre_id,
            "sort_by": "popularity.desc",
            "vote_count.gte": 100,
            "page": page,
        })
        return {
            "movies": [movie_card(m) for m in data["results"]],
            "page": data.get("page", 1),
            "total_pages": min(data.get("total_pages", 1), 10),
        }

@app.get("/api/recommendations")
async def get_home_recommendations():
    async with httpx.AsyncClient() as client:
        data = await tmdb_get(client, "/movie/top_rated")
        return {"movies": [movie_card(m) for m in data["results"][:8]]}

@app.get("/api/now-playing")
async def get_now_playing(page: int = 1):
    async with httpx.AsyncClient() as client:
        data = await tmdb_get(client, "/movie/now_playing", {"page": page})
        return {
            "movies": [movie_card(m) for m in data["results"]],
            "page": data.get("page", 1),
            "total_pages": min(data.get("total_pages", 1), 10),
        }

@app.get("/api/movie/{movie_id}")
async def get_movie_detail(movie_id: int):
    async with httpx.AsyncClient() as client:
        data = await tmdb_get(client, f"/movie/{movie_id}")
        poster = f"{TMDB_IMAGE_BASE}/w500{data['poster_path']}" if data.get("poster_path") else ""
        backdrop = f"{TMDB_IMAGE_BASE}/original{data.get('backdrop_path','')}" if data.get('backdrop_path') else ""
        return {
            "id": data.get("id"),
            "title": data.get("title", ""),
            "tagline": data.get("tagline", ""),
            "overview": data.get("overview", ""),
            "poster": poster,
            "backdrop": backdrop,
            "rating": round(data.get("vote_average", 0), 1),
            "votes": data.get("vote_count", 0),
            "runtime": data.get("runtime", 0),
            "release_date": data.get("release_date", ""),
            "genres": [g["name"] for g in data.get("genres", [])],
            "homepage": data.get("homepage", ""),
            "status": data.get("status", ""),
        }

@app.get("/api/movie/{movie_id}/cast")
async def get_movie_cast(movie_id: int):
    async with httpx.AsyncClient() as client:
        data = await tmdb_get(client, f"/movie/{movie_id}/credits")
        cast = []
        for member in data.get("cast", [])[:12]:
            photo = f"{TMDB_IMAGE_BASE}/w185{member['profile_path']}" if member.get("profile_path") else ""
            cast.append({
                "name": member.get("name", ""),
                "character": member.get("character", ""),
                "photo": photo,
            })
        return {"cast": cast}

@app.get("/api/movie/{movie_id}/providers")
async def get_watch_providers(movie_id: int):
    async with httpx.AsyncClient() as client:
        data = await tmdb_get(client, f"/movie/{movie_id}/watch/providers")
        results = data.get("results", {})
        region_data = results.get("IN") or results.get("US") or {}
        def fmt(providers):
            return [
                {
                    "name": p.get("provider_name", ""),
                    "logo": f"{TMDB_IMAGE_BASE}/w92{p['logo_path']}" if p.get("logo_path") else "",
                }
                for p in providers
            ]
        return {
            "stream": fmt(region_data.get("flatrate", [])),
            "rent": fmt(region_data.get("rent", [])),
            "buy": fmt(region_data.get("buy", [])),
            "link": region_data.get("link", ""),
        }

def extract_json_array(text: str):
    match = re.search(r'\[.*\]', text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except:
            return []
    return []

@app.post("/api/recommend")
async def recommend_movies(req: QueryRequest):
    prompt = f"The user asked: {req.query}. Please recommend exactly 6 movies that match this vibe. You must reply EXACTLY with a valid JSON array of strings containing ONLY the movie titles. Example: [\"The Matrix\", \"Inception\", \"Blade Runner\"]"

    headers = {
        "Authorization": f"Bearer {GENSARA_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "query": prompt,
        "promptos_id": GENSARA_PROMPT_ID,
        "temperature": 0.2
    }

    try:
        async with httpx.AsyncClient() as client:
            ai_resp = await client.post(GENSARA_URL, json=payload, headers=headers, timeout=30.0)
            if ai_resp.status_code != 200:
                return JSONResponse(status_code=500, content={"error": "Gensara API failed"})
            
            ai_data = ai_resp.json()
            if "response" in ai_data:
                reply_text = ai_data["response"]
            elif "choices" in ai_data and len(ai_data["choices"]) > 0:
                reply_text = ai_data["choices"][0].get("message", {}).get("content", "")
            elif "text" in ai_data:
                reply_text = ai_data["text"]
            elif "message" in ai_data:
                reply_text = ai_data["message"]
            else:
                reply_text = str(ai_data)

            movie_titles = extract_json_array(reply_text)
            if not movie_titles or not isinstance(movie_titles, list):
                movie_titles = ["The Matrix", "Inception", "Interstellar"]

            results = []
            for title in movie_titles[:6]:
                movie_added = False
                tmdb_url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={title}"
                try:
                    tmdb_resp = await client.get(tmdb_url, timeout=10.0)
                    if tmdb_resp.status_code == 200:
                        data = tmdb_resp.json()
                        if data.get("results"):
                            movie_info = data["results"][0]
                            poster_url = f"https://image.tmdb.org/t/p/w500{movie_info.get('poster_path')}" if movie_info.get('poster_path') else f"https://via.placeholder.com/500x750?text={title.replace(' ', '+')}"
                            results.append({
                                "id": movie_info.get("id"),
                                "title": movie_info.get("title", title),
                                "poster": poster_url,
                                "rating": round(movie_info.get("vote_average", 0.0), 1),
                                "overview": movie_info.get("overview", "No description available."),
                                "year": (movie_info.get("release_date") or "")[:4],
                            })
                            movie_added = True
                except:
                    pass
                
                if not movie_added:
                    results.append({
                        "title": title,
                        "poster": f"https://via.placeholder.com/500x750?text={title.replace(' ', '+')}",
                        "rating": "N/A",
                        "overview": f"A recommended movie based on your query."
                    })
            return {"movies": results}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

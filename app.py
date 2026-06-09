from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Spotify Recommendation System is Running"
    }
from fastapi import FastAPI
from routers import questions, results
from database import init_db
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="CHARACTR API",
    description="Personality Discovery Application",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],

    allow_credentials=False,

    allow_methods=["GET", "POST"],

    allow_headers=["Content-Type"]
)
init_db()

# Connect routers
app.include_router(questions.router)
app.include_router(results.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to CHARACTR!",
        "status": "Backend is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
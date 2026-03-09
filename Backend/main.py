from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.categories import router as categories_router
from routes.exercises import router as exercises_router

app = FastAPI(title="Exercise Tracker API")

# CORS for Vite frontend
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Exercise Tracker API is running"}

# API routes
app.include_router(categories_router, prefix="/api")
app.include_router(exercises_router, prefix="/api")
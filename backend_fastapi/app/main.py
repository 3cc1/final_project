from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.endpoints import router as events_router

app = FastAPI(title="Campus Event Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(events_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Campus Event Tracker API is running"}
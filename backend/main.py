from fastapi import FastAPI
from backend.api.routes.orchestrator import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Market Orchestrator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}

from fastapi import FastAPI
from .api import api_router
from .core.scheduler import start_scheduler

app = FastAPI(title="Orchestrix Shadow PM")
app.include_router(api_router)

@app.on_event("startup")
async def startup_event():
    start_scheduler()


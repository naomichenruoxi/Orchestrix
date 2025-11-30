from fastapi import APIRouter
from ...services.daily_report import generate_daily_report
from ...services.agent import ask_shadow_epm
from ...services.daily_report import generate_daily_report

router = APIRouter(tags=["EPM"])

@router.post("/ask")
async def ask_epm(req: dict):
    # Later use schemas, but this is fine for now
    answer = await ask_shadow_epm(req["question"])
    return {"answer": answer}

@router.post("/run-daily")
async def run_daily():
    path = generate_daily_report()
    return {"report_path": path}


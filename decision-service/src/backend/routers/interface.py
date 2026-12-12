from pathlib import Path

from backend.core import state
from backend.services import IHM, calibration, gaze, perf
from fastapi import APIRouter, BackgroundTasks, HTTPException
from fastapi.responses import HTMLResponse

backend_path = Path(__file__).parents[1]

async def _read_template(relative_path: str) -> str:
    return (backend_path / relative_path).read_text()

interface_router = APIRouter()


@interface_router.get("/interface/")
async def get_home():
    return HTMLResponse(content=await _read_template("templates/home/index.html"))


# TODO a enlever
@interface_router.get("/interface/gaze_visualisation")
async def get_gaze_visualisation(background_tasks: BackgroundTasks):
    background_tasks.add_task(gaze.gaze_visualisation)
    return HTMLResponse(content=await _read_template("templates/gaze_visualisation/index.html"))


@interface_router.get("/interface/calibration")
async def get_calibration(background_tasks: BackgroundTasks):
    if state.calibration_status == state.CalibrationStatus.RUNNING:
        raise HTTPException(status_code=409, detail="La calibration tourne déjà")

    background_tasks.add_task(calibration.calibration_task)

    return HTMLResponse(content=await _read_template("templates/calibration/index.html"))


@interface_router.get("/interface/perf")
async def get_perf(background_tasks: BackgroundTasks):
    background_tasks.add_task(perf.video_task)
    return HTMLResponse(content=await _read_template("templates/perf/index.html"))


@interface_router.get("/interface/IHM")
async def get_IHM(background_tasks: BackgroundTasks):
    background_tasks.add_task(IHM.IHM_task)
    return HTMLResponse(content=await _read_template("templates/IHM/index.html"))

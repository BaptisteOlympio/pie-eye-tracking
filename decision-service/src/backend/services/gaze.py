import asyncio

from backend.core import state
from backend.services import process_frame
from backend.services.connection_manager import manager


# -------------------------------
# Gaze Visualisation
# -------------------------------
async def gaze_visualisation():
    async with state.gaze_visualisation_lock:
        state.gaze_visualisation_status = state.GazeVisualisationStatus.RUNNING
    try:
        await process_gaze_visualisation()
    finally:
        async with state.gaze_visualisation_lock:
            state.gaze_visualisation_status = state.GazeVisualisationStatus.NOT_RUNNING


async def process_gaze_visualisation():
    while True:
        gaze = process_frame.process_frame.latest_gaze

        try:
            gaze = {"x": float(gaze[0]), "y": float(gaze[1])}
            await manager.broadcast(gaze, client_type="visualisation")
        except Exception as e:  # noqa: BLE001 -- intentional: keep worker loop alive on any error
            print(f"Erreur lors de l'envoi des données de gaze visualisation : {e}")
        await asyncio.sleep(1 / 30)

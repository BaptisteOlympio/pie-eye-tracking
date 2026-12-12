from pathlib import Path

from backend.routers.configuration import configuration_router
from backend.routers.interface import interface_router
from backend.routers.ws import ws_router
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

root_path = Path(__file__).parent

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     # 🔥 START LONG-RUNNING TASKS
#     process_task = asyncio.create_task(
#         process_frame.process_frame.process_frame()
#     )

#     try:
#         yield
#     finally:
#         # 🛑 GRACEFUL SHUTDOWN
#         process_task.cancel()

#         await asyncio.gather(
#             process_task,
#             return_exceptions=True,
# )

app = FastAPI()  # lifespan=lifespan


app.mount("/templates", StaticFiles(directory=root_path / "templates"), name="templates")
app.include_router(ws_router)
app.include_router(interface_router)
app.include_router(configuration_router)

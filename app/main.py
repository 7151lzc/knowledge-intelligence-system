from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.upload import router as upload_router
from app.api.chat import router as chat_router
from app.api.chunk import router as chunk_router
from app.api.history import router as history_router

app = FastAPI(title="Knowledge Intelligence System")

app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(chunk_router)
app.include_router(history_router)

app.mount(
    "/",
    StaticFiles(directory="web", html=True),
    name="web"
)

print(">>> MAIN LOADED")
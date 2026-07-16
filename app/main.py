from fastapi import FastAPI

from app.routes.ping import router as ping_router

app = FastAPI()
app.include_router(ping_router)

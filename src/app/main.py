# File: src/app/main.py
from fastapi import FastAPI
from .middleware.request_id import request_id_middleware
from .routers import health, auth, events, shifts, me

app = FastAPI(title="Demo-PulseWorksOne API", version="0.1.0")

app.middleware("http")(request_id_middleware)

# Register routers
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(events.router, prefix="/v1")
app.include_router(shifts.router, prefix="/v1")
app.include_router(me.router, prefix="/v1")

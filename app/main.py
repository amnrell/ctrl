
from fastapi import FastAPI
from app.routers import health, users, moods

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

import utils.transport
import utils.session
app = FastAPI(title="CTRL Backend")

API_PREFIX = "/api/v1"

app.include_router(health.router, prefix=API_PREFIX, tags=["health"])
app.include_router(users.router, prefix=API_PREFIX, tags=["users"])
app.include_router(moods.router, prefix=API_PREFIX, tags=["moods"])

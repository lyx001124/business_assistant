from fastapi import APIRouter

from backend.api import auth
from backend.api.v1 import chat, documents, health, sessions

router = APIRouter()
router.include_router(auth.router)
router.include_router(health.router)
router.include_router(sessions.router)
router.include_router(chat.router)
router.include_router(documents.router)

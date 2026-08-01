import asyncio

from fastapi import APIRouter, Depends

from backend.api.deps import get_container, get_current_user, get_db
from backend.container import Container
from backend.infrastructure.mysql.models import User
from backend.schemas.documents import DocumentSearchRequest


router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/reindex")
async def reindex(container: Container = Depends(get_container), _: User | None = Depends(get_current_user), db=Depends(get_db)) -> dict:
    return await asyncio.to_thread(container.docs.reindex)


@router.get("")
async def list_documents(container: Container = Depends(get_container), _: User | None = Depends(get_current_user)) -> list[dict]:
    return await asyncio.to_thread(container.docs.list_documents)


@router.post("/search")
async def search_documents(body: DocumentSearchRequest, container: Container = Depends(get_container), _: User | None = Depends(get_current_user)) -> dict:
    results = await asyncio.to_thread(container.docs.search, body.query, body.limit)
    return {"query": body.query, "results": results}

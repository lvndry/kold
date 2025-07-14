"""Just used to spin up the server and health check"""

from fastapi import APIRouter
from loguru import logger

router = APIRouter(prefix="/ping", tags=["ping"])


@router.get("")
async def ping():
    logger.info("Checking server health")
    return {"message": "pong"}

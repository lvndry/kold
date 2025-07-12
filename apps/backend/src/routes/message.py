import os
from enum import Enum

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..cold_message_generator import generate_cold_message

router = APIRouter(prefix="/message", tags=["message"])


class MessageType(str, Enum):
    HIRING = "hiring"
    JOB_SEEKING = "job_seeking"


class ColdMessageRequest(BaseModel):
    profile_url: str
    job_title: str
    type: MessageType


@router.post("")
async def get_cold_message(payload: ColdMessageRequest):
    email = os.getenv("LINKEDIN_EMAIL")
    password = os.getenv("LINKEDIN_PASSWORD")

    if not email or not password:
        raise HTTPException(status_code=400, detail="Linkedin credentials not found")

    cold_message = await generate_cold_message(
        linkedin_url=payload.profile_url,
        email=email,
        password=password,
        job_title=payload.job_title,
    )

    return {"cold_message": cold_message}

import os

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..cold_message_generator import (
    HiringPayload,
    JobSeekingPayload,
    MessageType,
    generate_cold_message,
)

router = APIRouter(prefix="/message", tags=["message"])


class ColdMessageRequest(BaseModel):
    profile_url: str
    type: MessageType
    job_title: str
    company_name: str | None


@router.post("")
async def get_cold_message(payload: ColdMessageRequest):
    email = os.getenv("LINKEDIN_EMAIL")
    password = os.getenv("LINKEDIN_PASSWORD")

    if not email or not password:
        raise HTTPException(status_code=400, detail="Linkedin credentials not found")

    generation_payload: HiringPayload | JobSeekingPayload | None = None

    if payload.type == MessageType.HIRING:
        if not payload.company_name:
            raise HTTPException(status_code=400, detail="Company name is required")

        generation_payload = HiringPayload(
            position_title=payload.job_title,
            company_name=payload.company_name,
        )
    elif payload.type == MessageType.JOB_SEEKING:
        generation_payload = JobSeekingPayload(
            position_title=payload.job_title,
            company_name=payload.company_name,
        )
    else:
        raise HTTPException(status_code=400, detail="Invalid message type")

    cold_message = await generate_cold_message(
        linkedin_url=payload.profile_url,
        credential_email=email,
        credential_password=password,
        payload=generation_payload,
    )

    return {"cold_message": cold_message}

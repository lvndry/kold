import os

from fastapi import APIRouter, HTTPException
from loguru import logger
from pydantic import BaseModel

from ..cold_message_generator import (
    ColdIntroductionPayload,
    HiringPayload,
    JobSeekingPayload,
    MessageType,
    generate_cold_message,
)

router = APIRouter(prefix="/message", tags=["message"])


class ColdMessageRequest(BaseModel):
    profile_url: str
    type: MessageType
    job_title: str | None = None
    company_name: str | None = None


@router.post("")
async def get_cold_message(payload: ColdMessageRequest):
    email = os.getenv("LINKEDIN_EMAIL")
    password = os.getenv("LINKEDIN_PASSWORD")

    if not email or not password:
        raise HTTPException(status_code=500, detail="Linkedin credentials not found")

    generation_payload: HiringPayload | JobSeekingPayload | ColdIntroductionPayload

    if payload.type == MessageType.HIRING:
        if not payload.company_name or not payload.job_title:
            logger.error("Company name or job title is required for hiring message")
            raise HTTPException(status_code=400, detail="Company name is required")

        generation_payload = HiringPayload(
            position_title=payload.job_title,
            company_name=payload.company_name,
        )
    elif payload.type == MessageType.JOB_SEEKING:
        if not payload.job_title:
            logger.error("Job title is required for job seeking message")
            raise HTTPException(status_code=400, detail="Job title is required")

        generation_payload = JobSeekingPayload(
            position_title=payload.job_title,
            company_name=payload.company_name,
        )
    elif payload.type == MessageType.COLD_INTRODUCTION:
        generation_payload = ColdIntroductionPayload()
    else:
        raise HTTPException(status_code=400, detail="Invalid message type")

    cold_message = await generate_cold_message(
        linkedin_url=payload.profile_url,
        credential_email=email,
        credential_password=password,
        payload=generation_payload,
    )

    return {"cold_message": cold_message}

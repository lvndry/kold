import asyncio
import os
from enum import Enum
from typing import cast

import litellm
from loguru import logger
from pydantic import BaseModel

from src.linkedin_profile_extractor import (
    LinkedInCredentials,
    ProfileData,
    extract_single_profile,
)


class MessageType(str, Enum):
    HIRING = "hiring"
    JOB_SEEKING = "job_seeking"
    COLD_INTRODUCTION = "cold_introduction"


class HiringPayload(BaseModel):
    """Payload for hiring a profile"""

    position_title: str
    company_name: str


class ColdIntroductionPayload(BaseModel):
    """Payload for cold introduction"""

    pass


class JobSeekingPayload(BaseModel):
    """Payload for job seeking"""

    position_title: str
    company_name: str | None


def _prepare_profile_data(profile_data: ProfileData) -> str:
    """Prepare profile data for prompt"""
    experience = profile_data.experience
    skills = ", ".join(profile_data.skills)

    experience_summary = ""
    if experience:
        recent_experience = experience[:6]
        experience_summary = ""
        for exp in recent_experience:
            title = exp.get("title", "")
            company = exp.get("company", "")
            duration = exp.get("duration", "")
            description = exp.get("description", "")
            experience_summary += (
                f"- {title} at {company} ({duration})\n{description}\n\n"
            )

    return f"""
Name: {profile_data.name}
Current Company: {profile_data.company}
About: {profile_data.about}
Experience: {experience_summary}
Skills: {skills}
"""


def _build_hiring_cold_message_prompt(
    profile_data: ProfileData,
    payload: HiringPayload,
) -> tuple[str, str]:
    prepared_profile_data = _prepare_profile_data(profile_data)

    system_prompt = """
You are an expert at writing personalized cold messages to hire profiles via LinkedIn. Create compelling, professional messages that highlight relevant experience and skills.
    """

    prompt = f"""
Please generate a personalized cold message for a job application based on the following LinkedIn profile information:
{prepared_profile_data}

Target Job: {payload.position_title}
Target Company: {payload.company_name}

Requirements for the cold message:
1. Be professional and concise (150-200 words)
2. Personalize based on the candidate's experience and skills
3. Show enthusiasm for the specific role and company
4. Include a clear call-to-action
5. Mention relevant experience that aligns with the target role
6. Use a friendly but professional tone

Generate the cold message:
"""

    return system_prompt, prompt


def _build_job_seeking_cold_message_prompt(
    profile_data: ProfileData,
    payload: JobSeekingPayload,
) -> tuple[str, str]:
    prepared_profile_data = _prepare_profile_data(profile_data)

    system_prompt = """
    You are an expert at writing personalized cold messages to be hired via LinkedIn. Create compelling, professional messages that helps me being hired by the profile given in context at the target job and company.
    """

    prompt = f"""
Please generate a personalized cold message to be hired by this profile based on the following LinkedIn profile information:

{prepared_profile_data}

Target Job: {payload.position_title or profile_data.experience[0].get("title", "")}
Target Company: {payload.company_name or profile_data.company}

Requirements for the cold message:
  1. Be professional and concise (150-200 words)
  2. Personalize based on the profile's experience and skills
  3. Show enthusiasm for the specific role and company
  4. Include a clear call-to-action
  5. Mention relevant experience that aligns with the target role
  6. Use a friendly but professional tone

Generate the cold message:
"""

    return system_prompt, prompt


def _build_cold_introduction_prompt(
    profile_data: ProfileData,
    payload: ColdIntroductionPayload,
) -> tuple[str, str]:
    prepared_profile_data = _prepare_profile_data(profile_data)

    system_prompt = """
    You are an expert at writing personalized cold messages to introduce myself to a profile via LinkedIn. Create compelling, professional messages that helps me being introduced to the profile given in context.
    """

    prompt = f"""
Please generate a personalized cold message to introduce myself to the following profile:

{prepared_profile_data}

Generate the cold message:
"""

    return system_prompt, prompt


async def generate_cold_message(
    linkedin_url: str,
    credential_email: str,
    credential_password: str,
    payload: HiringPayload | JobSeekingPayload | ColdIntroductionPayload,
) -> str:
    try:
        logger.info(f"Extracting profile data from: {linkedin_url}")
        profile_data = await extract_single_profile(
            credentials=LinkedInCredentials(
                email=credential_email, password=credential_password
            ),
            profile_url=linkedin_url,
            mistral_api_key=os.getenv("MISTRAL_API_KEY"),
        )

        if isinstance(payload, HiringPayload):
            system_prompt, prompt = _build_hiring_cold_message_prompt(
                profile_data, cast(HiringPayload, payload)
            )
        elif isinstance(payload, JobSeekingPayload):
            system_prompt, prompt = _build_job_seeking_cold_message_prompt(
                profile_data, cast(JobSeekingPayload, payload)
            )
        elif isinstance(payload, ColdIntroductionPayload):
            system_prompt, prompt = _build_cold_introduction_prompt(
                profile_data, cast(ColdIntroductionPayload, payload)
            )
        else:
            raise ValueError("Invalid payload type")

        # TODO: add web tool so that the LLM can fetch more infomration about the company and the job
        response = await litellm.acompletion(
            model="mistral/mistral-small-latest",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {"role": "user", "content": prompt},
            ],
            api_key=os.getenv("MISTRAL_API_KEY"),
            temperature=0.7,
            max_tokens=600,
        )

        cold_message = response.choices[0].message.content
        logger.info("Cold message generated successfully")

        return cold_message

    except Exception as e:
        logger.error(f"Failed to generate cold message: {e}")
        raise Exception(f"Cold message generation failed: {e}")


async def main():
    """Example usage of the cold message generator"""

    linkedin_url = "https://www.linkedin.com/in/reidhoffman/"
    email = os.getenv("LINKEDIN_EMAIL")
    password = os.getenv("LINKEDIN_PASSWORD")

    try:
        cold_message = await generate_cold_message(
            linkedin_url=linkedin_url,
            credential_email=email,
            credential_password=password,
            payload=HiringPayload(
                position_title="Senior Software Engineer",
                company_name="Google",
            ),
        )

        logger.debug("cold_message", cold_message)

    except Exception as e:
        logger.error(f"Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())

import asyncio
import os

import litellm
from loguru import logger

from src.linkedin_profile_extractor import LinkedInCredentials, extract_single_profile


async def generate_cold_message(
    linkedin_url: str,
    email: str,
    password: str,
    job_title: str | None = None,
    mistral_api_key: str | None = None,
) -> str:
    """
    Generate a personalized cold message for job applications based on LinkedIn profile data.

    Args:
        linkedin_url: LinkedIn profile URL to extract data from
        email: LinkedIn login email
        password: LinkedIn login password
        job_title: Target job title (optional)
        company_name: Target company name (optional)
        mistral_api_key: Mistral API key (optional, will use env var if not provided)
        download_path: Path to store downloaded PDFs

    Returns:
        str: Generated cold message
    """
    try:
        # Extract profile data
        logger.info(f"Extracting profile data from: {linkedin_url}")
        profile_data = await extract_single_profile(
            credentials=LinkedInCredentials(email=email, password=password),
            profile_url=linkedin_url,
            mistral_api_key=mistral_api_key,
        )

        # Prepare prompt for cold message generation
        prompt = _build_cold_message_prompt(profile_data, job_title)

        # TODO: add web tool so that the LLM can fetch more infomration about the company and the job
        response = await litellm.acompletion(
            model="mistral/mistral-small-latest",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert at writing personalized cold messages for job applications. Create compelling, professional messages that highlight relevant experience and skills.",
                },
                {"role": "user", "content": prompt},
            ],
            api_key=mistral_api_key or os.getenv("MISTRAL_API_KEY"),
            temperature=0.7,
            max_tokens=600,
        )

        cold_message = response.choices[0].message.content
        logger.info("Cold message generated successfully")

        return cold_message

    except Exception as e:
        logger.error(f"Failed to generate cold message: {e}")
        raise Exception(f"Cold message generation failed: {e}")


def _build_cold_message_prompt(
    profile_data,
    job_title: str | None = None,
) -> str:
    """
    Build a prompt for cold message generation based on profile data.

    Args:
        profile_data: Extracted LinkedIn profile data
        job_title: Target job title
        company_name: Target company name

    Returns:
        str: Formatted prompt for the LLM
    """
    # Extract relevant information from profile
    name = profile_data.name
    current_company = profile_data.company
    about = profile_data.about
    experience = profile_data.experience
    skills = profile_data.skills

    # Build experience summary
    experience_summary = ""
    if experience:
        recent_experience = experience[:6]
        experience_summary = "Recent experience:\n"
        for exp in recent_experience:
            title = exp.get("title", "Unknown")
            company = exp.get("company", "Unknown")
            duration = exp.get("duration", "")
            experience_summary += f"- {title} at {company} ({duration})\n"

    # Build skills summary
    skills_summary = ""
    if skills:
        skill_names = [skill.get("name", "") for skill in skills[:10]]  # Top 10 skills
        skills_summary = f"Key skills: {', '.join(skill_names)}"

    # Build the prompt
    prompt = f"""
Please generate a personalized cold message for a job application based on the following LinkedIn profile information:

Name: {name}
Current Company: {current_company}
About: {about}

{experience_summary}

{skills_summary}

Target Job: {job_title}

Requirements for the cold message:
1. Be professional and concise (150-200 words)
2. Personalize based on the candidate's experience and skills
3. Show enthusiasm for the specific role and company
4. Include a clear call-to-action
5. Mention relevant experience that aligns with the target role
6. Use a friendly but professional tone

Generate the cold message:
"""

    return prompt


async def main():
    """Example usage of the cold message generator"""

    linkedin_url = "https://www.linkedin.com/in/sandra-malumba/"
    email = os.getenv("LINKEDIN_EMAIL")
    password = os.getenv("LINKEDIN_PASSWORD")

    try:
        cold_message = await generate_cold_message(
            linkedin_url=linkedin_url,
            email=email,
            password=password,
            job_title="Senior Software Engineer",
        )

        print("Generated Cold Message:")
        print(cold_message)

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())

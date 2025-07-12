import os
from urllib.parse import urlencode

import httpx
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse

LINKEDIN_CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID")
LINKEDIN_CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI")

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/linkedin")
def linkedin_login():
    query = urlencode(
        {
            "response_type": "code",
            "client_id": LINKEDIN_CLIENT_ID,
            "redirect_uri": REDIRECT_URI,
            "scope": "r_liteprofile r_emailaddress",
            "state": "kold_dlok",
        }
    )
    url = f"https://www.linkedin.com/oauth/v2/authorization?{query}"
    return RedirectResponse(url)


@router.get("/linkedin/callback")
async def linkedin_callback(request: Request):
    code = request.query_params.get("code")
    if not code:
        raise HTTPException(status_code=400, detail="Missing code")

    token_url = "https://www.linkedin.com/oauth/v2/accessToken"
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "client_id": LINKEDIN_CLIENT_ID,
        "client_secret": LINKEDIN_CLIENT_SECRET,
    }

    async with httpx.AsyncClient() as client:
        token_resp = await client.post(token_url, data=data)
        token_resp.raise_for_status()
        access_token = token_resp.json()["access_token"]

        headers = {"Authorization": f"Bearer {access_token}"}
        profile_resp = await client.get(
            "https://api.linkedin.com/v2/me", headers=headers
        )
        email_resp = await client.get(
            "https://api.linkedin.com/v2/emailAddress?q=members&projection=(elements*(handle~))",
            headers=headers,
        )

    profile = profile_resp.json()
    email = email_resp.json()["elements"][0]["handle~"]["emailAddress"]

    return {
        "linkedin_id": profile["id"],
        "name": f"{profile['localizedFirstName']} {profile['localizedLastName']}",
        "email": email,
    }

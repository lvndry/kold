import asyncio
import os
import random
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse

import litellm
import pdfplumber
from loguru import logger
from playwright.async_api import (
    Browser,
    BrowserContext,
    Page,
    ViewportSize,
    async_playwright,
)
from pydantic import BaseModel

from src.exceptions import LinkedInLoginError, OCRExtractionError, PDFDownloadError

logger.add("logs/manual_extractor.log", rotation="1 day", retention="7 days")

USER_AGENTS = [
    # Chrome on Windows (most common)
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    # Chrome on macOS
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    # Firefox on Windows
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0",
    # Safari on macOS
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
    # Edge on Windows
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0",
]

SCREEN_RESOLUTIONS: list[ViewportSize] = [
    {"width": 1920, "height": 1080},
    {"width": 1366, "height": 768},
    {"width": 1536, "height": 864},
    {"width": 1440, "height": 900},
    {"width": 1600, "height": 900},
    {"width": 2560, "height": 1440},
    {"width": 1280, "height": 720},
]

# Common timezones
TIMEZONES = [
    "America/New_York",
    "America/Chicago",
    "America/Denver",
    "America/Los_Angeles",
    "Europe/London",
    "Europe/Paris",
    "Europe/Berlin",
    "Asia/Tokyo",
    "Asia/Shanghai",
    "Australia/Sydney",
]


def get_random_viewport() -> ViewportSize:
    """Get a random viewport size."""
    return random.choice(SCREEN_RESOLUTIONS)


def get_random_timezone() -> str:
    """Get a random timezone."""
    return random.choice(TIMEZONES)


def get_random_user_agent() -> str:
    """
    Get a random user agent from the predefined list.

    Returns:
        str: A randomly selected user agent string
    """
    return random.choice(USER_AGENTS)


class LinkedInCredentials(BaseModel):
    """LinkedIn login credentials"""

    email: str
    password: str


class ProfileData(BaseModel):
    """Extracted profile data"""

    name: str
    location: str
    about: str
    company: str
    experience: list[dict]
    education: list[dict]
    skills: list[str]
    languages: list[str]
    projects: list[dict]
    contact_info: dict


class LinkedInExtractorConfig(BaseModel):
    """Configuration for LinkedIn extractor"""

    download_path: str = "./downloads"
    headless: bool = False
    timeout: int = 50000
    wait_after_login: int = 1000


class LinkedInBrowser:
    """
    Handles browser automation for LinkedIn operations.

    This class manages a single browser instance and provides methods for:
    - Login to LinkedIn
    - Navigate to profiles
    - Download PDFs
    """

    def __init__(
        self, credentials: LinkedInCredentials, config: LinkedInExtractorConfig
    ):
        self.credentials = credentials
        self.config = config
        self.browser: Browser | None = None
        self.context: BrowserContext | None = None
        self.page: Page | None = None

    async def start(self) -> None:
        """Initialize and start the browser"""
        try:
            playwright = await async_playwright().start()
            self.browser = await playwright.chromium.launch(
                headless=self.config.headless,
                slow_mo=random.randint(50, 200),
                args=[
                    "--no-sandbox",
                    "--disable-blink-features=AutomationControlled",
                    "--disable-dev-shm-usage",
                    "--disable-web-security",
                    "--disable-features=TranslateUI",
                    "--disable-extensions",
                    "--disable-plugins",
                    "--disable-images",
                    "--disable-javascript-harmony-shipping",
                    "--disable-background-timer-throttling",
                    "--disable-backgrounding-occluded-windows",
                    "--disable-renderer-backgrounding",
                    "--disable-field-trial-config",
                    "--disable-back-forward-cache",
                    "--disable-ipc-flooding-protection",
                    "--password-store=basic",
                    "--use-mock-keychain",
                    "--no-default-browser-check",
                    "--no-first-run",
                    "--disable-default-apps",
                    "--disable-popup-blocking",
                    "--disable-prompt-on-repost",
                    "--disable-hang-monitor",
                    "--disable-sync",
                    "--disable-background-networking",
                    "--metrics-recording-only",
                    "--no-report-upload",
                    "--enable-automation=false",
                    "--exclude-switches=enable-automation",
                    "--disable-client-side-phishing-detection",
                ],
            )

            self.context = await self.browser.new_context(
                user_agent=get_random_user_agent(),
                viewport=get_random_viewport(),
                locale="en-US",
                timezone_id=get_random_timezone(),
                java_script_enabled=True,
                ignore_https_errors=True,
                accept_downloads=True,
                permissions=["geolocation"],
                color_scheme=random.choice(["light", "dark"]),
                extra_http_headers={
                    # "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                    # "Accept-Language": "en-US,en;q=0.9",
                    # "Accept-Encoding": "gzip, deflate, br",
                    # "DNT": "1",
                    # "Connection": "keep-alive",
                    # "Upgrade-Insecure-Requests": "1",
                    # "Sec-Fetch-Dest": "document",
                    # "Sec-Fetch-Mode": "navigate",
                    # "Sec-Fetch-Site": "none",
                    # "Sec-Fetch-User": "?1",
                    # "Cache-Control": "max-age=0",
                },
            )

            # Add stealth scripts
            # await self.context.add_init_script("""
            #    // Remove webdriver property
            #    Object.defineProperty(navigator, 'webdriver', {
            #        get: () => false,
            #    });
            #
            #    // Mock chrome object
            #    window.chrome = {
            #        runtime: {},
            #        loadTimes: function() {},
            #        csi: function() {},
            #        app: {}
            #    };
            #
            #    // Mock plugins
            #    Object.defineProperty(navigator, 'plugins', {
            #        get: () => [1, 2, 3, 4, 5],
            #    });
            #
            #    // Mock languages
            #    Object.defineProperty(navigator, 'languages', {
            #        get: () => ['en-US', 'en'],
            #    });
            #
            #    // Mock permissions
            #    const originalQuery = window.navigator.permissions.query;
            #    window.navigator.permissions.query = (parameters) => (
            #        parameters.name === 'notifications' ?
            #            Promise.resolve({ state: Notification.permission }) :
            #            originalQuery(parameters)
            #    );
            #
            #    // Mock canvas fingerprinting
            #    const getContext = HTMLCanvasElement.prototype.getContext;
            #    HTMLCanvasElement.prototype.getContext = function(contextType) {
            #        if (contextType === '2d') {
            #            const context = getContext.apply(this, arguments);
            #            const getImageData = context.getImageData;
            #            context.getImageData = function() {
            #                const imageData = getImageData.apply(this, arguments);
            #                for (let i = 0; i < imageData.data.length; i += 4) {
            #                    imageData.data[i] += Math.floor(Math.random() * 10) - 5;
            #                    imageData.data[i + 1] += Math.floor(Math.random() * 10) - 5;
            #                    imageData.data[i + 2] += Math.floor(Math.random() * 10) - 5;
            #                }
            #                return imageData;
            #            };
            #            return context;
            #        }
            #        return getContext.apply(this, arguments);
            #    };
            # """)

            self.page = await self.context.new_page()

            # set hardware concurrency to 4
            # await self.page.evaluate(
            #     "() => { Object.defineProperty(navigator, 'hardwareConcurrency', { get: () => 4 }); }"
            # )

            logger.info("Browser started successfully")

        except Exception as e:
            logger.error(f"Failed to start browser: {e}")
            raise LinkedInLoginError(f"Browser startup failed: {e}")

    async def login(self) -> bool:
        """
        Login to LinkedIn using provided credentials.

        Returns:
            bool: True if login successful, raises exception otherwise
        """
        try:
            if not self.page:
                await self.start()

            assert self.page is not None

            logger.info("Logging into LinkedIn...")
            await self.page.goto(
                "https://www.linkedin.com/login", timeout=self.config.timeout
            )

            # Fill login form
            await self.page.wait_for_selector(
                "#username", timeout=self.config.timeout, strict=False
            )
            await self.page.fill("#username", self.credentials.email)
            await self.page.fill("#password", self.credentials.password)
            try:
                await self.page.eval_on_selector(
                    "#rememberMeOptIn-checkbox", "el => el.click()", strict=False
                )
            except Exception as e:
                logger.warning(f"Failed to click remember me checkbox: {e}")
                pass

            await self.page.click('button[type="submit"]')

            # Wait for login to complete
            await asyncio.sleep(self.config.wait_after_login / 1000)

            # Verify login success
            current_url = self.page.url
            if "challenge" in current_url or "checkpoint" in current_url:
                raise LinkedInLoginError(
                    "Login requires additional verification (2FA or captcha)"
                )

            if "feed" in current_url or "mynetwork" in current_url:
                logger.info("Successfully logged into LinkedIn")
                return True

            raise LinkedInLoginError("Login failed - unexpected redirect")

        except Exception as e:
            logger.error(f"LinkedIn login failed: {e}")
            raise LinkedInLoginError(f"Login failed: {e}")

    async def navigate_to_profile(self, profile_url: str) -> None:
        """
        Navigate to a specific LinkedIn profile.

        Args:
            profile_url: Full LinkedIn profile URL
        """
        try:
            if not self.page:
                await self.start()

            assert self.page is not None

            logger.info(f"Navigating to profile: {profile_url}")
            await self.page.goto(profile_url, timeout=self.config.timeout)
            if "login" in self.page.url or "checkpoint" in self.page.url:
                logger.error("Login requires additional verification (2FA or captcha)")
                raise LinkedInLoginError(
                    "Login requires additional verification (2FA or captcha)"
                )

            logger.info("Profile loaded successfully")

        except Exception as e:
            logger.error(f"Failed to navigate to profile: {e}")
            raise

    async def click_more_button(self) -> None:
        """
        Click the "More actions" button to open the dropdown menu.
        """
        try:
            assert self.page is not None

            logger.info(f"Page URL: {self.page.url}")
            logger.info("Clicking More actions button")

            # Wait for and click the More actions button
            await self.page.eval_on_selector(
                'button[aria-label="More actions"]', "el => el.click()"
            )

            logger.info("Clicked More actions button")

        except Exception as e:
            logger.error(f"Failed to click More actions button: {e}")
            raise PDFDownloadError(f"More actions button click failed: {e}")

    async def click_save_to_pdf(self) -> None:
        """
        Click the "Save to PDF" div after the dropdown is open.
        """
        logger.info("Clicking Save to PDF")
        try:
            assert self.page is not None

            # Wait for and click the Save to PDF div
            await self.page.wait_for_selector(
                'div[aria-label="Save to PDF"]',
                timeout=self.config.timeout,
                state="visible",
            )
            await self.page.click('div[aria-label="Save to PDF"]')
            logger.info("Clicked Save to PDF")
        except Exception as e:
            logger.error(f"Failed to click Save to PDF: {e}")
            raise PDFDownloadError(f"Save to PDF click failed: {e}")

    async def download_pdf(self, filename: str) -> str:
        """
        Download the current page as PDF.

        Args:
            filename: Name for the downloaded PDF file

        Returns:
            str: Path to the downloaded PDF file
        """
        try:
            logger.info("Downloading PDF")
            assert self.page is not None

            # Set up download path
            download_path = Path(self.config.download_path)
            download_path.mkdir(exist_ok=True)
            pdf_path = download_path / filename

            # Click More button to open dropdown, then Save to PDF
            async with self.page.expect_download() as download_info:
                max_retries = 3
                retry_delay = 2

                for attempt in range(max_retries):
                    try:
                        await self.click_more_button()
                        await asyncio.sleep(1)  # Wait for dropdown to open
                        await self.click_save_to_pdf()
                        break
                    except Exception as e:
                        if attempt == max_retries - 1:
                            raise e
                        logger.warning(
                            f"Attempt {attempt + 1} failed, retrying in {retry_delay}s: {e}"
                        )
                        await asyncio.sleep(retry_delay)

            download = await download_info.value
            await download.save_as(pdf_path)

            logger.info(f"PDF downloaded: {pdf_path}")
            return str(pdf_path)

        except Exception as e:
            logger.error(f"PDF download failed: {e}")
            raise PDFDownloadError(f"PDF download failed: {e}")

    async def close(self) -> None:
        """Close browser and cleanup resources"""
        try:
            if self.browser:
                await self.browser.close()
                logger.info("Browser closed")
        except Exception as e:
            logger.error(f"Error closing browser: {e}")


class PDFExtractor:
    """
    Extracts information from PDFs using Mistral AI.

    This class handles:
    - PDF text extraction using pdfplumber
    - AI-powered analysis to extract name and location
    """

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("MISTRAL_API_KEY")
        if not self.api_key:
            raise ValueError("You must provide a LLM API key")

    async def extract_text_from_pdf(self, pdf_path: str) -> str | None:
        """
        Extract text content from a PDF file.

        Args:
            pdf_path: Path to the PDF file

        Returns:
            str: Extracted text content
        """
        try:
            logger.info(f"Extracting text from: {pdf_path}")

            extracted_text = ""
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        extracted_text += page_text + "\n"

            if not extracted_text.strip():
                logger.warning("No text extracted from PDF")
                return None

            logger.info(f"Extracted {len(extracted_text)} characters")
            return extracted_text.strip()

        except Exception as e:
            logger.error(f"Text extraction failed: {e}")
            raise OCRExtractionError(f"Text extraction failed: {e}")

    async def extract_profile_data(self, pdf_path: str) -> ProfileData:
        """
        Extract name and location from PDF using Mistral AI.

        Args:
            pdf_path: Path to the PDF file

        Returns:
            ProfileData: Extracted name and location
        """
        try:
            raw_text = await self.extract_text_from_pdf(pdf_path)

            prompt = f"""
            Extract the person's information from this LinkedIn profile text.

            Text: {raw_text}

            Return a JSON object with the following fields:
            name: str
            location: str (city, state/country)
            about: str
            company: str
            experience: list[
                {{
                    "title": str,
                    "company": str,
                    "duration": str,
                    "description": str,
                }}
            ]
            education: list[
                {{
                    "school": str,
                    "degree": str,
                    "duration": str,
                }}
            ]
            skills: list[str]
            languages: list[str]
            projects: list[
                {{
                    "name": str,
                    "description": str,
                    "duration": str,
                }}
            ]
            contact_info: {{
                "phone": str,
                "email": str,
            }}

            If not found leave the field empty.
            """

            try:
                response = await litellm.acompletion(
                    model="mistral/mistral-small-latest",
                    messages=[{"role": "user", "content": prompt}],
                    api_key=self.api_key,
                    response_format={
                        "type": "json_object",
                    },
                )

                result_json = response.choices[0].message.content
                return ProfileData.model_validate_json(result_json)
            except Exception as e:
                logger.error(f"AI extraction failed: {e}")
                raise e
        except Exception as e:
            logger.error(f"Profile data extraction failed: {e}")
            raise OCRExtractionError(f"Profile data extraction failed: {e}")


class LinkedInExtractor:
    """
    Main class for LinkedIn profile extraction.

    This class orchestrates the complete workflow:
    1. Login to LinkedIn
    2. Navigate to profile
    3. Download PDF
    4. Extract data using AI
    """

    def __init__(
        self,
        credentials: LinkedInCredentials,
        config: LinkedInExtractorConfig | None = None,
        mistral_api_key: str | None = None,
    ):
        self.credentials = credentials
        self.config = config or LinkedInExtractorConfig()
        self.browser = LinkedInBrowser(credentials, self.config)
        self.ocr_extractor = PDFExtractor(mistral_api_key)

    async def extract_profile(self, profile_url: str) -> ProfileData:
        """
        Extract a single LinkedIn profile.

        Args:
            profile_url: LinkedIn profile URL
            filename: Optional custom filename for PDF

        Returns:
            ProfileData: Extracted profile information
        """
        try:
            prepared_url = prepare_url(profile_url)
            logger.info(f"Starting extraction: {prepared_url}")

            user_id = self._extract_user_id_from_url(prepared_url)
            filename = f"linkedin_profile_{user_id}.pdf"

            pdf_path = Path(self.config.download_path) / filename

            if pdf_path.exists():
                logger.info(f"PDF already exists: {pdf_path}")
                # Extract data from existing PDF
                profile_data = await self.ocr_extractor.extract_profile_data(
                    str(pdf_path)
                )
                return profile_data

            # Step 1: Login
            await self.browser.login()

            # Step 2: Navigate to profile
            await self.browser.navigate_to_profile(prepared_url)

            # Step 3: Download PDF
            pdf_path_str = await self.browser.download_pdf(filename)

            # Step 4: Extract data
            profile_data = await self.ocr_extractor.extract_profile_data(pdf_path_str)

            logger.info("Profile extraction completed")
            return profile_data

        except Exception as e:
            logger.error(f"Profile extraction failed: {e}")
            raise
        finally:
            await self.browser.close()

    async def batch_extract_profiles(
        self, profile_urls: list[str]
    ) -> list[ProfileData]:
        """
        Extract multiple LinkedIn profiles.

        Args:
            profile_urls: List of LinkedIn profile URLs

        Returns:
            list[ProfileData]: List of extracted profile data
        """
        results = []

        try:
            # Login once for batch processing
            await self.browser.login()

            for i, url in enumerate(profile_urls):
                try:
                    logger.info(f"Processing {i + 1}/{len(profile_urls)}: {url}")

                    # Check if PDF already exists
                    user_id = self._extract_user_id_from_url(url)
                    filename = f"linkedin_profile_{user_id}.pdf"
                    pdf_path = Path(self.config.download_path) / filename

                    if pdf_path.exists():
                        logger.info(f"PDF already exists for {url}: {pdf_path}")
                        # Extract data from existing PDF
                        profile_data = await self.ocr_extractor.extract_profile_data(
                            str(pdf_path)
                        )
                        results.append(profile_data)
                        continue

                    # Navigate and download
                    await self.browser.navigate_to_profile(url)
                    pdf_path_str = await self.browser.download_pdf(filename)

                    # Extract data
                    profile_data = await self.ocr_extractor.extract_profile_data(
                        pdf_path_str
                    )
                    results.append(profile_data)

                    # Be respectful with delays
                    await asyncio.sleep(2)

                except Exception as e:
                    logger.error(f"Failed to process {url}: {e}")
            return results

        finally:
            await self.browser.close()

    def _extract_user_id_from_url(self, profile_url: str) -> str | None:
        """
        Extract user ID from LinkedIn profile URL.

        Args:
            profile_url: LinkedIn profile URL

        Returns:
            str: User ID

        Example:
            "https://www.linkedin.com/in/john-doe" -> "john-doe"
        """

        # Extract the part after /in/
        user_id = profile_url.split("/in/")[-1]
        # Remove any query parameters
        user_id = user_id.split("?")[0]
        # Handle URLs with or without trailing slash
        user_id = user_id.rstrip("/")

        return user_id


def add_locale_to_linkedin_url(profile_url: str, locale: str = "en_US") -> str:
    """
    Add locale parameter to LinkedIn profile URL using proper URL parsing.

    Args:
        profile_url: LinkedIn profile URL

    Returns:
        str: URL with locale parameter added
    """
    parsed = urlparse(profile_url)
    query_params = parse_qs(parsed.query)

    # Add locale parameter
    query_params["locale"] = [locale]

    # Rebuild query string
    new_query = urlencode(query_params, doseq=True)

    # Reconstruct URL
    new_url = urlunparse(
        (
            parsed.scheme,
            parsed.netloc,
            parsed.path,
            parsed.params,
            new_query,
            parsed.fragment,
        )
    )

    return new_url


def prepare_url(profile_url: str) -> str:
    """
    Prepare LinkedIn profile URL for extraction by adding necessary parameters.

    Args:
        profile_url: LinkedIn profile URL

    Returns:
        str: Prepared URL with locale parameter

    Raises:
        ValueError: If URL is not a valid LinkedIn profile URL
    """
    # Validate URL format and prepend https:// if missing
    if not profile_url.startswith(("https://")):
        profile_url = f"https://{profile_url}"
        logger.info(f"Prepended https:// to URL: {profile_url}")
    elif profile_url.startswith("http://"):
        profile_url = profile_url.replace("http://", "https://", 1)
        logger.info(f"Upgraded http:// to https://: {profile_url}")

    if "linkedin.com" not in profile_url:
        raise ValueError("URL must be a LinkedIn URL")

    if "/in/" not in profile_url:
        raise ValueError("URL must be a LinkedIn profile URL (contain /in/)")

    # Check if there's a username after /in/
    parts = profile_url.split("/in/")
    if len(parts) != 2 or not parts[1].strip():
        raise ValueError("URL must include a username after /in/")

    # Basic URL structure validation
    try:
        parsed = urlparse(profile_url)
        if not parsed.scheme or not parsed.netloc or not parsed.path:
            raise ValueError("Invalid URL structure")
    except Exception as e:
        raise ValueError(f"Invalid URL format: {e}")

    return add_locale_to_linkedin_url(profile_url)


# Convenience functions
async def extract_single_profile(
    credentials: LinkedInCredentials,
    profile_url: str,
    download_path: str = "./downloads",
    mistral_api_key: str | None = None,
) -> ProfileData:
    """
    Extract a single LinkedIn profile (convenience function).

    Args:
        credentials: LinkedIn credentials
        profile_url: Profile URL to extract
        download_path: Directory to save PDFs
        mistral_api_key: Mistral AI API key

    Returns:
        ProfileData: Extracted profile information
    """
    config = LinkedInExtractorConfig(download_path=download_path)

    extractor = LinkedInExtractor(
        credentials=credentials, config=config, mistral_api_key=mistral_api_key
    )

    return await extractor.extract_profile(profile_url)


async def extract_multiple_profiles(
    email: str,
    password: str,
    profile_urls: list[str],
    download_path: str = "./downloads",
    mistral_api_key: str | None = None,
) -> list[ProfileData]:
    """
    Extract multiple LinkedIn profiles (convenience function).

    Args:
        email: LinkedIn email
        password: LinkedIn password
        profile_urls: List of profile URLs
        download_path: Directory to save PDFs
        mistral_api_key: Mistral AI API key

    Returns:
        list[ProfileData]: List of extracted profile data
    """
    credentials = LinkedInCredentials(email=email, password=password)
    config = LinkedInExtractorConfig(download_path=download_path)

    extractor = LinkedInExtractor(
        credentials=credentials,
        config=config,
        mistral_api_key=mistral_api_key,
    )

    return await extractor.batch_extract_profiles(profile_urls)


# Example usage
if __name__ == "__main__":

    async def main():
        email = os.getenv("LINKEDIN_EMAIL")
        password = os.getenv("LINKEDIN_PASSWORD")
        credentials = LinkedInCredentials(email=email, password=password)

        config = LinkedInExtractorConfig()

        extractor = LinkedInExtractor(
            credentials=credentials,
            config=config,
            mistral_api_key=os.getenv("MISTRAL_API_KEY"),
        )

        try:
            profile_url = "https://www.linkedin.com/in/mathias-frachon/"
            profile_data = await extractor.extract_profile(profile_url)

            logger.info(f"profile_data: {profile_data}")

        except Exception as e:
            logger.error(f"Extraction failed: {e}")

    asyncio.run(main())

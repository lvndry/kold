import asyncio
import os
import re
from typing import Any, Dict, List

from crawl4ai import (  # type: ignore
    AsyncWebCrawler,
    BrowserConfig,
    CacheMode,
    CrawlerRunConfig,
    LLMConfig,
    LXMLWebScrapingStrategy,
)
from crawl4ai.extraction_strategy import LLMExtractionStrategy  # type: ignore
from dotenv import load_dotenv
from loguru import logger
from pydantic import BaseModel

load_dotenv()


class ScrappingOutput(BaseModel):
    full_name: str
    headline: str
    company: str
    location: str
    about: str
    experience: List[dict]
    education: List[dict]
    skills: List[str]
    languages: List[str]
    projects: str
    contact_info: dict


class PageContentOutput(BaseModel):
    title: str
    main_content: str
    key_details: List[str]
    metadata: dict


class LinkedInScraper:
    """
    A class to scrape LinkedIn profiles and pages using Crawl4AI.

    This scraper handles LinkedIn URL extraction with proper error handling,
    rate limiting considerations, and configurable extraction strategies.
    """

    def __init__(self, max_retries: int = 3):
        """
        Initialize the LinkedIn scraper.

        Args:
            api_key: Crawl4AI API key. If None, will try to use environment variable.
            max_retries: Maximum number of retry attempts for failed requests.
        """
        API_KEY = os.getenv("MISTRAL_API_KEY")
        if not API_KEY:
            raise ValueError("MISTRAL_API_KEY environment variable is not set")

        self.max_retries = max_retries
        self.llm_extraction_strategy = LLMExtractionStrategy(
            llm_config=LLMConfig(
                provider="mistral/mistral-small-latest",
                api_token=API_KEY,
            ),
            extraction_type="schema",
            input_type="html",
            instruction="""
            You are given the content of a LinkedIn profile. Extract the following information and return it in **structured JSON format**.
            If a field is missing or not available, return `null` for that field.

            Fields to extract:

            - `full_name`: The full name of the person.
            - `headline`: The main title or headline under the name.
            - `current_company`: The person's current company or organization.
            - `location`: The geographic location listed on the profile.
            - `about`: The "About" section or summary of the person.
            - `experience`: A list of professional experiences. Each item should include:
              - `title`: Job title
              - `company`: Company name
              - `location`: Job location (if available)
              - `date_range`: Start and end dates
              - `description`: Job description
            - `education`: A list of educational experiences. Each item should include:
              - `school`: Institution name
              - `degree`: Degree or certification obtained
              - `field_of_study`: Major or area of study
              - `date_range`: Start and end dates
            - `skills`: List of skills (limit to top 10 if too many).
            - `languages`: Languages spoken or listed.
            - `contact_info`: Email, phone, or other contact details (if available).
            - `profile_picture_url`: Link to the profile picture (if available).
            - `projects`: Notable projects mentioned on the profile, if any. Each item should include:
              - `name`: Project title
              - `description`: Short summary
              - `link`: URL if provided

            Instructions:
            - Maintain the field names exactly as above.
            - Do not fabricate or infer data.
            - Do not include extra commentary.
            - Output only the JSON.
""",
            output_schema=ScrappingOutput.model_json_schema(),
            apply_chunking=True,
            chunk_token_threshold=2000,
            overlap_rate=0.3,
            extra_args={"temperature": 0.0},
            verbose=True,
        )

        self._initialize_crawler()

    def _initialize_crawler(self) -> None:
        """Initialize the Crawl4AI crawler with appropriate configuration."""
        try:
            browser_config = BrowserConfig(user_agent_mode="random")
            self.crawler = AsyncWebCrawler(config=browser_config)

            logger.info("LinkedIn scraper initialized successfully")
        except Exception as e:
            logger.error("Failed to initialize crawler: %s", e)
            raise

    def _validate_linkedin_url(self, url: str) -> bool:
        """
        Validate if the provided URL is a valid LinkedIn URL.

        Args:
            url: The URL to validate

        Returns:
            bool: True if valid LinkedIn URL, False otherwise
        """
        if not url:
            return False

        # Normalize the URL by prepending https:// if missing
        url_normalized = url.lower().strip()
        if not url_normalized.startswith(("https://")):
            url_normalized = f"https://{url_normalized}"

        if not re.match(
            r"^https?://(?:www\.)?linkedin\.com/in/[a-zA-Z0-9_-]+$", url_normalized
        ):
            return False

        return True

    async def extract_profile_content(self, linkedin_url: str) -> Dict[str, Any] | None:
        """
        Extract content from a LinkedIn profile URL.

        Args:
            linkedin_url: The LinkedIn profile URL to scrape

        Returns:
            Dict containing extracted content and metadata

        Raises:
            ValueError: If URL is invalid
            Exception: If scraping fails
        """
        # Normalize the URL by prepending https:// if missing
        url_normalized = linkedin_url.strip()
        if not url_normalized.startswith(("https://")):
            url_normalized = f"https://{url_normalized}"

        if not self._validate_linkedin_url(url_normalized):
            raise ValueError(f"Invalid LinkedIn URL: {linkedin_url}")

        logger.info(f"Starting extraction for URL: {url_normalized}")

        try:
            run_config = CrawlerRunConfig(
                extraction_strategy=self.llm_extraction_strategy,
                cache_mode=CacheMode.ENABLED,
            )

            browser_config = BrowserConfig(user_agent_mode="random")
            async with AsyncWebCrawler(config=browser_config) as crawler:
                result = await crawler.arun(url=url_normalized, config=run_config)

                if result.success:
                    logger.info(f"Successfully extracted content from {url_normalized}")
                    logger.debug(f"Extracted content: {result.extracted_content}")
                    self.llm_extraction_strategy.show_usage()
                    return result
                else:
                    logger.error(
                        "Extraction failed for %s: %s", url_normalized, result.error
                    )
                    return {
                        "success": False,
                        "url": url_normalized,
                        "error": result.error,
                        "extracted_content": None,
                    }

        except Exception as e:
            logger.error(f"Exception during extraction for {url_normalized}: {e}")
            return {
                "success": False,
                "url": url_normalized,
                "error": str(e),
                "extracted_content": None,
            }

        """
        Extract general content from any LinkedIn page (not just profiles).

        Args:
            linkedin_url: The LinkedIn page URL to scrape

        Returns:
            Dict containing extracted content and metadata
        """
        # Normalize the URL by prepending https:// if missing
        url_normalized = linkedin_url.strip()
        if not self._validate_linkedin_url(url_normalized):
            raise ValueError(f"Invalid LinkedIn URL: {linkedin_url}")

        logger.info(f"Starting general page extraction for URL: {url_normalized}")

        try:
            run_config = CrawlerRunConfig(extraction_strategy=LXMLWebScrapingStrategy())
            result = await self.crawler.arun(
                url=url_normalized,
                config=run_config,
            )

            if result.success:
                logger.info(
                    f"Successfully extracted page content from {url_normalized}"
                )
                return result
            else:
                logger.error(
                    f"Page extraction failed for {url_normalized}: {result.error}"
                )
                return {
                    "success": False,
                    "url": url_normalized,
                    "error": result.error,
                    "extracted_content": None,
                }

        except Exception as e:
            logger.error(f"Exception during page extraction for {url_normalized}: {e}")
            return {
                "success": False,
                "url": url_normalized,
                "error": str(e),
                "extracted_content": None,
            }

    def close(self) -> None:
        """Clean up resources."""
        if self.crawler:
            try:
                # Clean up any resources if needed
                logger.info("LinkedIn scraper resources cleaned up")
            except Exception as e:
                logger.error(f"Error during cleanup: {e}")


if __name__ == "__main__":

    async def main() -> None:
        test_url = "https://www.linkedin.com/in/landry-monga"

        scraper = LinkedInScraper()
        try:
            result = await scraper.extract_profile_content(test_url)
            logger.debug(f"Profile extraction result: {result}")
        finally:
            scraper.close()

    # Run the example
    asyncio.run(main())

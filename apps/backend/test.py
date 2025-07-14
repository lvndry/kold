import asyncio

from playwright.async_api import async_playwright


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            proxy={
                "server": "http://brd.superproxy.io:33335",
                "username": "brd-customer-hl_f804ad3b-zone-residential_proxy1",
                "password": "1b6gzs1kf56v",
            },
        )
        context = await browser.new_context(ignore_https_errors=True)
        page = await context.new_page()
        try:
            await page.goto("https://www.linkedin.com/", timeout=60000)
            await page.screenshot(path="example.png")
            print("Page loaded")
        except Exception as e:
            print(f"Error loading page: {e}")
        await browser.close()


asyncio.run(main())

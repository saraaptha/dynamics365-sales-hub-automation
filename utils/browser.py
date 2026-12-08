
from playwright.sync_api import sync_playwright


def start_browser():

    playwright = sync_playwright().start()

    browser = playwright.chromium.launch(
        headless=False,
        slow_mo=1000,
        args=["--start-maximized"]
    )

    context = browser.new_context(
        no_viewport=True
    )

    page = context.new_page()

    return playwright, browser, context, page


def close_browser(playwright, browser):

    browser.close()
    playwright.stop()

from playwright.sync_api import sync_playwright
import time
def before_scenario(context, scenario):
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=False, slow_mo=3000)
    context.page = context.browser.new_page()


def after_scenario(context, scenario):
    if hasattr(context, "browser") and context.browser:
        time.sleep(3)
        context.browser.close()
    if hasattr(context, "playwright") and context.playwright:
        context.playwright.stop()
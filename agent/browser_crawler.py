from playwright.async_api import async_playwright
from agent.utils import log

ASANA_HOME = "https://app.asana.com/0/home"

class BrowserCrawler:

    async def crawl_asana(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context()
            page = await context.new_page()

            log("➡️ Opening Asana...")
            await page.goto(ASANA_HOME)

            log("⏳ Please log in manually. After Asana fully loads, come back here and press Enter.")
            input()

            # Detect active tab (Asana may open a new one)
            if len(context.pages) > 1:
                page = context.pages[-1]

            log("⏳ Waiting for main content to load...")
            try:
                await page.wait_for_selector("body", timeout=10000)
            except:
                log("⚠️ Body not detected, continuing anyway...")

            log("📸 Taking screenshot safely...")
            try:
                await page.screenshot(path="agent_output/asana_full.png", full_page=True)
            except Exception as e:
                log(f"⚠️ Screenshot failed: {e}")
                # Try fallback: omit full_page
                await page.screenshot(path="agent_output/asana_full.png")

            log("📄 Extracting DOM...")
            try:
                dom = await page.content()
            except Exception as e:
                log(f"⚠️ DOM capture failed: {e}")
                dom = "<div>DOM Extraction Failed</div>"

            log("🎨 Extracting CSS...")
            try:
                css = await page.evaluate("""
                    () => {
                        const styles = {};
                        for (const sheet of document.styleSheets) {
                            try {
                                for (const rule of sheet.cssRules) {
                                    styles[rule.selectorText] = rule.cssText;
                                }
                            } catch(e) {}
                        }
                        return styles;
                    }
                """)
            except Exception as e:
                log(f"⚠️ CSS extraction failed: {e}")
                css = {}

            await browser.close()

            return dom, css, "agent_output/asana_full.png"

import os
import asyncio
from agent.browser_crawler import BrowserCrawler
from agent.dom_extractor import write_sanitized_html
from agent.style_extractor import StyleExtractor
from agent.component_generator import ComponentGenerator
from agent.nextjs_generator import NextJSGenerator
from agent.utils import log

class Orchestrator:
    def __init__(self, output_dir="frontend-output"):
        self.output_dir = output_dir
        self.crawler = BrowserCrawler()
        self.style_extractor = StyleExtractor()
        self.component_generator = ComponentGenerator()
        self.nextjs_generator = NextJSGenerator()

    async def run(self):
        log("🚀 Starting the Frontend Replication Agent")

        # Step 1: Crawl Asana
        log("🔍 Crawling Asana...")
        raw_dom, raw_styles, screenshot = await self.crawler.crawl_asana()

        # Step 2: Sanitize + Save DOM
        log("🧼 Sanitizing DOM...")
        html_output = os.path.join(self.output_dir, "public", "asana_dom.html")
        os.makedirs(os.path.join(self.output_dir, "public"), exist_ok=True)
        write_sanitized_html(raw_dom, html_output)

        # Step 3: Process CSS (optional)
        log("🎨 Processing CSS styles...")
        style_map = self.style_extractor.parse(raw_styles)

        # Step 4: Generate Next.js page files
        log("⚛️ Generating Next.js components...")
        self.component_generator.generate_components(raw_dom, style_map, output_dir=self.output_dir)

        # Step 5: Create Next.js project structure
        log("📦 Creating Next.js project...")
        self.nextjs_generator.create_project(self.output_dir)

        # Step 6: Copy screenshot
        if screenshot and os.path.exists(screenshot):
            import shutil
            shutil.copy(screenshot, os.path.join(self.output_dir, "public", "asana_full.png"))

        log("✨ Agent completed successfully!")
        log(f"📁 Output created inside: {self.output_dir}")


if __name__ == "__main__":
    try:
        asyncio.run(Orchestrator().run())
    except Exception as e:
        print("❌ Agent crashed:", e)

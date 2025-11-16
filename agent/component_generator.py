# agent/component_generator.py
import os

class ComponentGenerator:

    def generate_components(self, dom_tree, css_map, output_dir="frontend-output"):
        """
        dom_tree: BeautifulSoup body (string or soup)
        css_map: not used heavily now
        This method will:
        - write the sanitized HTML (dom_tree) to output_dir/public/asana_dom.html
        - generate a Next.js page that fetches that file and injects it via innerHTML
        """
        os.makedirs(os.path.join(output_dir, "public"), exist_ok=True)

        # dom_tree may be a BeautifulSoup object or string. Convert to string
        html_str = str(dom_tree)

        # Write the sanitized HTML file (we expect dom_extractor to call write_sanitized_html instead;
        # as a safety fallback, write raw dom here)
        with open(os.path.join(output_dir, "public", "asana_dom.html"), "w", encoding="utf-8") as f:
            f.write("<!doctype html>\n<html><head><meta charset='utf-8'></head><body>")
            f.write(html_str)
            f.write("</body></html>")

        # Generate Next.js page code that fetches and injects the HTML at runtime
        page_js = '''import { useEffect } from "react";

export default function AsanaClone() {
  useEffect(() => {
    async function load() {
      try {
        const res = await fetch("/asana_dom.html");
        const html = await res.text();
        const container = document.getElementById("asana-container");
        if (container) {
          container.innerHTML = html;
        }
      } catch (e) {
        console.error("Failed to load Asana HTML:", e);
      }
    }
    load();
  }, []);

  return (
    <div style={{ padding: 12, background: "#f8f8f8", minHeight: "100vh" }}>
      <div id="asana-container" />
    </div>
  );
}
'''
        # write the Next.js page
        pages_dir = os.path.join(output_dir, "pages")
        os.makedirs(pages_dir, exist_ok=True)
        with open(os.path.join(pages_dir, "index.js"), "w", encoding="utf-8") as f:
            f.write(page_js)

        return {"Home": page_js}

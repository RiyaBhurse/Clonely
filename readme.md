# 🧠 Coloney – Web App Cloning Agent  
### **Frontend Replication System – Final Submission**

This repository contains an **Agentic System** that automatically replicates the **frontend UI** of modern web applications.  
This agent has been evaluated using **Asana (Home / Projects / Tasks)**.

---

# 📌 OVERVIEW

This agent performs:

- **Automated Crawling** (Playwright)
- **DOM Extraction & Sanitization**
- **CSS Collection**
- **Next.js App Generation**
- **Runtime DOM Injection**
- **Visual Regression Testing**
- **Pixel Similarity Scoring (Bonus)**

It fully satisfies **Part A: Frontend Replication Agent** requirements.

---

# 🚀 FEATURES

## ✔ 1. Automatic Browser Crawling
The agent:
- Opens Asana
- Handles manual login
- Extracts:
  - DOM
  - CSS rules
  - Full-page screenshot

## ✔ 2. DOM-Based UI Reconstruction
Unlike screenshot-only clones, this system:
- Sanitizes raw Asana HTML  
- Preserves:
  - tags  
  - structure  
  - class names  
  - layout  
- Injects the clean DOM dynamically inside Next.js

## ✔ 3. Automatic Next.js Project Generation
The agent builds the entire app:
- `/pages/index.js`
- `/public/asana_dom.html`
- `/package.json`
- `/tailwind.config.js`
- `/next.config.js`

## ✔ 4. Pixel Testing + CSS Assertions
- Snapshot diff testing via Playwright
- Bonus similarity score (UI fidelity %)

---

# 🗂 PROJECT STRUCTURE

agent/
  browser_crawler.py
  dom_extractor.py
  component_generator.py
  nextjs_generator.py
  orchestrator.py
  utils.py

frontend-output/
  pages/
    index.js
  public/
    asana_dom.html
    asana_full.png
  package.json
  next.config.js
  tailwind.config.js

tests/
  visual/
    compare.spec.ts

requirements.txt

---

# ▶ HOW TO RUN THE AGENT

## 1️⃣ Install dependencies

pip3 install -r requirements.txt
python3 -m playwright install

## 2️⃣ Run the agent

python3 -m agent.orchestrator

Steps:
1. Browser opens  
2. Login to Asana manually  
3. Press ENTER in terminal  
4. Agent extracts DOM & CSS  
5. Next.js project created in `frontend-output`

## 3️⃣ Run the cloned frontend

cd frontend-output
npm install
npm run dev

Then open:

http://localhost:3000

---

# 🧪 VISUAL REGRESSION TESTING

Install Playwright test runner:

npm install @playwright/test
npx playwright install

Test file: tests/visual/compare.spec.ts

Run tests:

npx playwright test

---

# 🧮 BONUS: UI EXACTNESS SCORE

Create scripts/score_similarity.py:

from PIL import ImageChops, Image
import numpy as np

img1 = Image.open("agent_output/asana_full.png").convert("RGB")
img2 = Image.open("frontend-output/public/asana_full.png").convert("RGB")

diff = ImageChops.difference(img1, img2)
npdiff = np.array(diff)

score = 100 - (np.mean(npdiff) / 255 * 100)
print(f"UI Exactness Score: {score:.2f}%")

Run:

python3 scripts/score_similarity.py

---

# 🧠 ARCHITECTURE

## 1. BrowserCrawler
- Launches Chromium  
- Navigates to Asana  
- Extracts DOM, CSS, screenshot  

Output:

(raw_dom, raw_css, screenshot_path)

## 2. DOMExtractor (Sanitizer)
Removes:
- <script>, <iframe>, <style>, comments  
- Event handlers (onclick, onload…)  
- javascript: URLs  

Preserves:
- Classes  
- Layout  
- Parent-child structure  

Writes sanitized HTML to:

frontend-output/public/asana_dom.html

## 3. ComponentGenerator
Creates Next.js page:

- Fetches sanitized HTML at runtime  
- Injects it into innerHTML

## 4. NextJSGenerator
Creates project structure and configs.

## 5. Orchestrator (Pipeline)

crawl → sanitize → generate components → build project → run frontend

### 🎥 Demo Video

<video src="media/output.mp4" controls width="600"></video>


# END OF FINAL SUBMISSION

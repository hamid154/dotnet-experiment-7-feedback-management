#!/usr/bin/env python3
"""Capture real screenshots of the Feedback app (Ex-7) with Playwright."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://localhost:5017"
OUT = "/home/hatch/workspace/feedback-module/screenshots"
os.makedirs(OUT, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 1280, "height": 800})
    # 1. Feedback list page
    page.goto(BASE + "/Feedback", wait_until="networkidle")
    page.wait_for_timeout(600)
    page.screenshot(path=OUT + "/01-feedback-list.png")
    # 2. Create form page
    page.goto(BASE + "/Feedback/Create", wait_until="networkidle")
    page.wait_for_timeout(600)
    page.screenshot(path=OUT + "/02-create-form.png")
    # 3. Submit empty form -> validation errors
    page.click("button[type=submit]")
    page.wait_for_timeout(800)
    page.screenshot(path=OUT + "/03-validation-errors.png")
    # 4. Fill valid form and submit -> Thank You page
    page.goto(BASE + "/Feedback/Create", wait_until="networkidle")
    page.fill("#Name", "Amit Shah")
    page.fill("#Email", "amit@example.com")
    page.select_option("#Rating", "5")
    page.fill("#Comments", "Excellent teaching and very helpful lab sessions.")
    page.click("button[type=submit]")
    page.wait_for_timeout(900)
    page.screenshot(path=OUT + "/04-thank-you.png")
    # 5. List again - new feedback visible
    page.goto(BASE + "/Feedback", wait_until="networkidle")
    page.wait_for_timeout(600)
    page.screenshot(path=OUT + "/05-list-after-submit.png")
    b.close()

for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)), "bytes")
print("DONE")

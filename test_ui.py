import sys
import time
from playwright.sync_api import sync_playwright

def run_e2e_diagnostic():
    print("▶ Starting Headless Browser Validation Matrix...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for attempt in range(5):
            try:
                page.goto("http://127.0.0.1:5001", timeout=3000)
                print("⚡ Local web server connection locked successfully.")
                break
            except Exception:
                print(f"Waiting for server port connection... (Attempt {attempt+1}/5)")
                time.sleep(1)
        else:
            print("❌ Error: Playwright could not bind to port 5001")
            browser.close()
            return False

        try:
            assert "MindVault" in page.title(), "Title Assert Verification Failed!"
            page.wait_for_selector("text=Knowledge Fabric", timeout=3000)
            page.wait_for_selector("text=Capture Knowledge", timeout=3000)
            print("✓ Verified UI: Knowledge Fabric and Capture Knowledge panels found.")
            page.screenshot(path="verification_screenshot.png", full_page=True)
            print("✓ Validation Snapshot safely saved to 'verification_screenshot.png'")
            browser.close()
            return True
        except Exception as err:
            print(f"❌ Diagnostic Failure Exception: {err}")
            browser.close()
            return False

if __name__ == "__main__":
    sys.exit(0 if run_e2e_diagnostic() else 1)

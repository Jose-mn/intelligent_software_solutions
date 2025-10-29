"""
login_test.py
Selenium script to automate tests for the local sample_login_page.html.
Place file at:
week4_ai_in_software_engineering/part2_practical/task2_automated_testing/login_test.py

Preconditions / Setup:
- Install Selenium: pip install selenium
- Download ChromeDriver matching your Chrome version OR use webdriver-manager to automate.
  (pip install webdriver-manager)
- Open sample_login_page.html in a local HTTP server or use file:// path.
  For Chrome, file:// works but some features may be restricted. Recommended:
  python -m http.server 8000  (run in the folder with sample_login_page.html)
  Then browse to http://localhost:8000/sample_login_page.html
"""

import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
# optional: use webdriver_manager to auto-download chromedriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

def run_tests(base_url="http://localhost:8000/sample_login_page.html"):
    """
    Runs two tests:
    1) Valid credentials -> expects success message
    2) Invalid credentials -> expects error message
    Prints results to stdout and returns a dict summary.
    """
    # Setup Chrome WebDriver
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")  # run headless so CI can run it; remove for debugging GUI
    driver = webdriver.Chrome(service=service, options=options)

    results = {}

    try:
        # ---------- Valid credentials test ----------
        driver.get(base_url)
        time.sleep(0.5)  # wait for page load
        driver.find_element(By.ID, "username").send_keys("valid_user")
        driver.find_element(By.ID, "password").send_keys("valid_pass")
        driver.find_element(By.ID, "login-button").click()
        time.sleep(0.5)
        # Check result text
        res_text = driver.find_element(By.ID, "result").text
        passed = "dashboard" in res_text.lower() or "login successful" in res_text.lower()
        results['valid_credentials'] = {"passed": passed, "message": res_text}

        # Save screenshot
        screenshot_path_valid = os.path.join(os.getcwd(), "valid_test_result.png")
        driver.save_screenshot(screenshot_path_valid)
        print(f"Saved screenshot: {screenshot_path_valid}")

        # ---------- Invalid credentials test ----------
        driver.get(base_url)
        time.sleep(0.2)
        driver.find_element(By.ID, "username").clear()
        driver.find_element(By.ID, "password").clear()
        driver.find_element(By.ID, "username").send_keys("wrong_user")
        driver.find_element(By.ID, "password").send_keys("bad_pass")
        driver.find_element(By.ID, "login-button").click()
        time.sleep(0.5)
        res_text = driver.find_element(By.ID, "result").text
        passed = "invalid" in res_text.lower() or "please try" in res_text.lower()
        results['invalid_credentials'] = {"passed": passed, "message": res_text}

        screenshot_path_invalid = os.path.join(os.getcwd(), "invalid_test_result.png")
        driver.save_screenshot(screenshot_path_invalid)
        print(f"Saved screenshot: {screenshot_path_invalid}")

    except NoSuchElementException as e:
        print("Test failed due to missing element:", str(e))
        results['error'] = str(e)
    finally:
        driver.quit()

    # Print summary to console
    for test, r in results.items():
        print(f"{test}: {r}")
    return results

if __name__ == "__main__":
    # By default, the script expects you to run a local http server in the folder with sample_login_page.html:
    # python -m http.server 8000
    # Then run this script from any folder.
    run_tests()

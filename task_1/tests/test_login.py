# tests/test_login.py
import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# CONFIG - update these for your target site
LOGIN_URL = "https://the-internet.herokuapp.com/login"   # << replace with actual login page
VALID_USER = {"username": "valid_user", "password": "valid_pass"}
INVALID_USER = {"username": "invalid_user", "password": "wrong_pass"}
SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "..", "screenshots")

# Ensure screenshot directory exists
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

@pytest.fixture(scope="module")
def driver():
    # Use webdriver-manager to install and use the right chromedriver automatically
    service = ChromeService(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    # Comment out headless if you want to watch the browser:
    options.add_argument("--headless=new")  # use "--headless" if "--headless=new" unsupported
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(service=service, options=options)
    driver.set_window_size(1280, 800)
    yield driver
    driver.quit()

def do_login(driver, username, password):
    driver.get(LOGIN_URL)
    wait = WebDriverWait(driver, 10)
    # Adjust selectors to match the page under test
    user_el = wait.until(EC.presence_of_element_located((By.ID, "username")))
    pass_el = driver.find_element(By.ID, "password")
    btn = driver.find_element(By.ID, "login-btn")

    user_el.clear()
    user_el.send_keys(username)
    pass_el.clear()
    pass_el.send_keys(password)
    btn.click()

def save_screenshot(driver, filename):
    path = os.path.join(SCREENSHOT_DIR, filename)
    driver.save_screenshot(path)
    return path

def test_login_valid_credentials(driver):
    do_login(driver, VALID_USER["username"], VALID_USER["password"])
    wait = WebDriverWait(driver, 10)
    # Example success condition: dashboard URL change or presence of element with id 'welcome'
    try:
        wait.until(lambda d: "dashboard" in d.current_url or d.find_elements(By.ID, "welcome"))
        save_screenshot(driver, "login_valid.png")
    except Exception:
        save_screenshot(driver, "login_valid_failure.png")
        pytest.fail("Valid login did not reach the dashboard or show welcome element")

def test_login_invalid_credentials(driver):
    do_login(driver, INVALID_USER["username"], INVALID_USER["password"])
    wait = WebDriverWait(driver, 10)
    try:
        # Example failure condition: error element appears
        wait.until(EC.presence_of_element_located((By.ID, "error")))
        save_screenshot(driver, "login_invalid.png")
    except Exception:
        save_screenshot(driver, "login_invalid_no_error.png")
        pytest.fail("Invalid login did not show an error message")

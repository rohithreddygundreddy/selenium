import logging
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# ---------------- Logging Setup ---------------- #
logging.basicConfig(
    filename="test_log.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("🚀 Starting the Selenium login script...")

try:
    # ---------------- Setup Chrome Options ---------------- #
    chrome_options = Options()
    chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])  # suppress DevTools/GCM logs

    logging.info("Setting up Chrome driver...")
    driver = webdriver.Chrome(options=chrome_options)  # clean Chrome without spam logs
    wait = WebDriverWait(driver, 10)
    logging.info("Chrome driver setup complete.")

    # ---------------- Open URL ---------------- #
    url = "http://127.0.0.1:5500/index.html"
    logging.info(f"Navigating to URL: {url}")
    driver.get(url)

    # ---------------- Login Flow ---------------- #
    logging.info("Waiting for username field...")
    username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    password_field = wait.until(EC.presence_of_element_located((By.NAME, "password")))

    # Enter credentials
    username = "test1"
    password = "Test@1234"  # make sure this exists in your backend

    logging.info(f"Entering username: {username}")
    username_field.send_keys(username)

    logging.info("Entering password...")
    password_field.send_keys(password)

    # Click login button
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Login']")))
    logging.info("Clicking Login button...")
    login_button.click()

    # ---------------- Verify Login ---------------- #
    logging.info("Waiting for profile page...")
    wait.until(EC.presence_of_element_located((By.XPATH, "//h2[contains(text(), 'Welcome')]")))

    logging.info("✅ Login successful, profile page loaded!")

    # pause so you can see the page
    time.sleep(5)

except Exception as e:
    logging.error("❌ An error occurred during script execution.", exc_info=True)

finally:
    logging.info("Closing browser.")
    driver.quit()
    logging.info("Script finished.")

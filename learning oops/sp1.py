# main.py
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import logging

# --- Configuration ---
LOGIN_URL = "http://127.0.0.1:5500/index.html"
USERNAME = "abcd"
PASSWORD = "Abcd@1234"

logging.basicConfig(
    filename="test.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def login_and_navigate():
    try:
        logging.info("Setting up the Chrome WebDriver...")
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        logging.info("WebDriver setup successful.")

        # --- Navigation ---
        logging.info(f"Navigating to: {LOGIN_URL}")
        driver.get(LOGIN_URL)
        time.sleep(2)

        # --- Login ---
        logging.info(f"Entering username: {USERNAME}")
        driver.find_element(By.ID, "username").send_keys(USERNAME)
        time.sleep(1)

        logging.info("Entering password...")
        driver.find_element(By.ID, "password").send_keys(PASSWORD)
        time.sleep(1)

        logging.info("Clicking the login button...")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(2)

        # --- Handle popup (JavaScript alert) ---
        try:
            logging.info("Checking for popup after login...")
            alert = driver.switch_to.alert
            logging.info(f"Popup text: {alert.text}")
            alert.accept()  # Use .dismiss() if you want to cancel instead
            logging.info("Popup closed successfully.")
        except Exception:
            logging.info("No popup appeared after login.")

        # --- Verification ---
        try:
            logout_link = driver.find_element(By.LINK_TEXT, "Logout")
            logging.info("Login successful! 'Logout' link found.")
            logging.info(f"Current URL is: {driver.current_url}")
        except Exception as e:
            logging.error("Login failed. Could not find the 'Logout' link.")
            logging.error(f"Error details: {e}")

    except Exception as e:
        logging.error(f"An error occurred: {e}")

    finally:
        if 'driver' in locals() and driver:
            logging.info("Closing the browser.")
            driver.quit()

if __name__ == "__main__":
    login_and_navigate()

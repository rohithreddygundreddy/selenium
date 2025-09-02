import logging
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- Configuration ---
LOGIN_URL = "http://127.0.0.1:5500/index.html"   # ✅ Make sure this is the right page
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
       # driver.maximize_window()
        wait = WebDriverWait(driver, 10)  # wait up to 10 sec

        logging.info(f"Navigating to: {LOGIN_URL}")
        driver.get(LOGIN_URL)

        # --- Login ---
        logging.info(f"Entering username: {USERNAME}")
        username_field = wait.until(
            EC.presence_of_element_located((By.ID, "loginUsername"))  # change if different
        )
        username_field.send_keys(USERNAME)

        logging.info("Entering password...")
        password_field = wait.until(
            EC.presence_of_element_located((By.ID, "loginPassword"))  # change if different
        )
        password_field.send_keys(PASSWORD)
        logging.info("Password entered successfully.")

        logging.info("Clicking the login button...")
        login_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        )
        login_button.click()
        logging.info("Login button clicked.")
        time.sleep(2)  # wait for potential page load
        # --- Handle popup ---
        try:
            alert = wait.until(EC.alert_is_present())
            logging.info(f"Popup text: {alert.text}")
            alert.accept()
            logging.info("Popup closed successfully.")
        except Exception:
            logging.info("No popup appeared after login.")

        # --- Verification ---
        try:
            logout_link = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "button.btn-secondary"))
            )
            logging.info("found logout button")
            logout_link.click()
            logging.info("Logout sucessful.")
            logging.info(f"Current URL is: {driver.current_url}")
        except Exception as e:
            logging.error("Login failed. Could not find the 'Logout' link.")
            logging.error(f"Error details: {e}")

    except Exception as e:
        logging.error(f"An error occurred: {e}")

    finally:
        if 'driver' in locals() and driver:
            logging.info("Closing the browser.")
            time.sleep(4)
            driver.quit()

if __name__ == "__main__":
    login_and_navigate()

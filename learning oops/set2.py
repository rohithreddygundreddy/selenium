from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import time

logging.basicConfig(
    filename="check_errors.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def login_and_navigate():
    try:
        logging.info("started testing")
        #driver = webdriver.chrome(service=ChromeService(ChromeDriverManager().install()))
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        wait = WebDriverWait(driver, 10)
        driver.get("http://127.0.0.1:5500/index.html")
        logging.info("page title: %s",driver.title)
        user= wait.until(
                    EC.presence_of_element_located((By.ID, "loginUsername"))  # change if different
                )
        logging.info("found username field")
        user.send_keys(" ")
        logging.info("username provided successfully")
        password=wait.until(
                    EC.presence_of_element_located((By.ID, "loginPassword"))  # change if different
                )
        logging.info("found password field")
        password.send_keys(" ")
        logging.info("password provided successfully")
        time.sleep(1)
        login= wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "#loginForm button.btn-primary"))
            )
        logging.info("found login button")
        login.click()
        logging.info("clicked login button")
        try:
            error_msg = wait.until(
                EC.presence_of_element_located((By.ID, "statusMessage"))
            )
            logging.warning(f"Login failed: {error_msg.text}")
        except Exception:
            logging.info("No error message found after login attempt (login may have succeeded).")
            time.sleep(1)
        
            try:
                logging.info("finding all users details")
                users = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-tab='users']")))
                users.click()
                logging.info("Switched to All users tab.")
                load_users=wait.until(EC.element_to_be_clickable((By.ID, "loadUsersBtn")))
                logging.info("found load users button")
                load_users.click()
                logging.info("clicked load users button")
                time.sleep(1)
            
            except Exception as e:
                logging.error("Doesn't found All users")
                
            try:
                logout=wait.until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-secondary"))
                        )
                logging.info("found logout button")
                logging.info("login successful")
                logout.click()
                time.sleep(1)
                logging.info("clicked logout button")
                logging.info("logout successful")
                time.sleep(1)
            except Exception as e:
                logging.error("logout not found")
                logging.error(f"Exception: {e}")
                
            try:
                alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
                logging.info(f"Popup text: {alert.text}")
                alert.accept()
                logging.info("Popup closed successfully.")
            except Exception:
                logging.info("No popup appeared after login.")
                
    except Exception as e:
        logging.error(f"An error occurred: {e}")

    try:
        register_tab = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-tab='register']")))
        register_tab.click()
        logging.info("Switched to Register tab.")
        logging.info("Registering a new user")
        ruser=wait.until(
            EC.presence_of_element_located((By.ID, "registerUsername"))
        )
        logging.info("found register username field")
        ruser.send_keys("admin3")
        remail=wait.until(
            EC.presence_of_element_located((By.ID,"registerEmail" ))
        )
        logging.info("found register email field")
        remail.send_keys("admin3@gmail.com")
        logging.info("email provided successfully")
        rpassword=wait.until(
            EC.presence_of_element_located((By.ID, "registerPassword"))
        )

        logging.info("found register password field")  
        rpassword.send_keys("Admin@123")
        logging.info("password provided successfully")
        register=wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#registerForm button.btn-primary"))
        )
        time.sleep(1)
        logging.info("found register button")
        register.click()
        logging.info("clicked register button")
        try:
    # Wait for error message (adjust selector to match your HTML error container)
            error_msg = wait.until(
                EC.presence_of_element_located((By.ID, "statusMessage"))
            )
            logging.warning(f"Registration failed: {error_msg.text}")
        except Exception:
            logging.info("No error message found after registration attempt (registration may have succeeded).")

            time.sleep(1)
            logging.info("registered successfully")
            try:
                alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
                logging.info(f"Popup text: {alert.text}")
                alert.accept()
                logging.info("Popup closed successfully.")
            except Exception:
                logging.info("No popup appeared after registation.")
            try:
                logging.info("finding all users details")
                users = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-tab='users']")))
                users.click()
                logging.info("Switched to All users tab.")
                load_users=wait.until(EC.element_to_be_clickable((By.ID, "loadUsersBtn")))
                logging.info("found load users button")
                load_users.click()
                logging.info("clicked load users button")
                time.sleep(1)
            
            except Exception as e: 
                logging.error("Doesn't found All users")
            
            
        except Exception as e:
            logging.error("Doesn't found register")
        
    finally:
        if 'driver' in locals() and driver:
            logging.info("Closing the browser.")
            time.sleep(4)
            driver.quit()
        

#if __name__ == "__main__":
login_and_navigate()
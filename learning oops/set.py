from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import logging
import time

logging.basicConfig(
    filename="test.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.info("started testing")
driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5500/index.html")
logging.info("page title: %s",driver.title)
user_field=driver.find_element(By.NAME, "username")
logging.info("found username field")
user_field.send_keys("abcd")
logging.info("username provided successfully")
pass_field=driver.find_element(By.NAME, "password")
logging.info("found password field")
pass_field.send_keys("Abcd@1234")
logging.info("password provided successfully")
logins=driver.find_element(By.ID, "Login")
logging.info("found login button")
logins.click()
logging.info("clicked login button")
logging.info("login successful")

time.sleep(4)
driver.quit()
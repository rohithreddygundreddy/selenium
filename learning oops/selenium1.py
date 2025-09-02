from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import logging

logging.basicConfig(
    filename="test_log.log",           # log file name
    level=logging.INFO,                # log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.info("Starting the Selenium WebDriver")
driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5500/index.html")
logging.info("Page title is: %s", driver.title)
try:
    ele=driver.find_element(By.LINK_TEXT, "login")
    ele.send_keys("login")
    logging.info("Search input provided successfully")

except Exception as e:
    logging.error("Error occured: %s",e)
#print(driver.title)

time.sleep(2)
driver.quit()

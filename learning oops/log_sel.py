import logging
from selenium import webdriver

# 1. Configure logging
logging.basicConfig(
    filename="test_log.log",           # log file name
    level=logging.INFO,                # log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# 2. Example WebDriver code with logging
driver = webdriver.Chrome()

try:
    logging.info("Opening my homepage")
    driver.get("http://127.0.0.1:5500/basic_site.html#")

    logging.info("Page title is: %s", driver.title)

    # Simulate finding element
    search_box = driver.find_element("name", "q")
    search_box.send_keys("Selenium logging example")

    logging.info("Search input provided successfully")

except Exception as e:
    logging.error("Error occurred: %s", e)

finally:
    driver.quit()
    logging.info("Browser closed")

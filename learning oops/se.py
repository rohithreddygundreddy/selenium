from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging, time

# ----------------- Config -----------------
url = "http://127.0.0.1:5500/index.html"
USERNAME = "admin"
PASSWORD = "admin@123"
TIMEOUT = 12
# ------------------------------------------

logging.basicConfig(
    filename="test_log.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def wait_for_page_ready(driver, timeout=TIMEOUT):
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

def try_click_login_entrypoint(driver, wait):
    """
    Try a variety of common 'Login' entry points: nav link, header button, etc.
    If none exist, silently continue (maybe the login form is already visible).
    """
    login_locators = [
        (By.ID, "login-btn"),
        (By.CSS_SELECTOR, "[data-testid='login'], [data-test='login']"),
        # Buttons/links with visible text "Login" / "Log in" / "Sign in"
        (By.XPATH, "//button[normalize-space()='Login' or normalize-space()='Log in' or normalize-space()='Sign in']"),
        (By.XPATH, "//a[normalize-space()='Login' or normalize-space()='Log in' or normalize-space()='Sign in']"),
        # Any element with role=button and text
        (By.XPATH, "//*[@role='button'][.//*[normalize-space()='Login' or normalize-space()='Log in' or normalize-space()='Sign in'] or normalize-space()='Login' or normalize-space()='Log in' or normalize-space()='Sign in']"),
    ]
    for by, sel in login_locators:
        try:
            el = wait.until(EC.element_to_be_clickable((by, sel)))
            el.click()
            logging.info("Clicked login entrypoint via %s: %s", by, sel)
            # small pause to allow modal/form render
            time.sleep(0.3)
            return True
        except TimeoutException:
            continue
        except Exception as e:
            logging.info("Tried %s %s but could not click: %s", by, sel, e)
            continue
    logging.info("No explicit login entrypoint needed or found; proceeding.")
    return False

def switch_into_iframe_if_needed(driver):
    """
    Some login forms are inside iframes; scan iframes and switch into the first
    one that contains a password field. Return True if switched, else False.
    """
    driver.switch_to.default_content()
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    for i, frame in enumerate(iframes):
        try:
            driver.switch_to.frame(frame)
            # quick probe for a password field
            if driver.find_elements(By.XPATH, "//input[@type='password']"):
                logging.info("Switched into iframe index %d containing login form.", i)
                return True
            driver.switch_to.default_content()
        except Exception:
            driver.switch_to.default_content()
            continue
    return False

def find_username_field(ctx, wait):
    # Try a variety of typical username/email locators
    candidates = [
        (By.ID, "username"), (By.NAME, "username"),
        (By.ID, "email"), (By.NAME, "email"),
        (By.CSS_SELECTOR, "input[type='email']"),
        (By.XPATH, "//input[contains(translate(@placeholder,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'username')]"),
        (By.XPATH, "//input[contains(translate(@placeholder,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'email')]"),
        (By.CSS_SELECTOR, "input[type='text']"),
    ]
    for by, sel in candidates:
        try:
            el = wait.until(EC.presence_of_element_located((by, sel)))
            if el.is_displayed():
                return el
        except TimeoutException:
            continue
    return None

def find_password_field(ctx, wait):
    candidates = [
        (By.ID, "password"), (By.NAME, "password"),
        (By.CSS_SELECTOR, "input[type='password']"),
        (By.XPATH, "//input[contains(translate(@placeholder,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'password')]"),
    ]
    for by, sel in candidates:
        try:
            el = wait.until(EC.presence_of_element_located((by, sel)))
            if el.is_displayed():
                return el
        except TimeoutException:
            continue
    return None

def click_login_submit(ctx, wait, within=None):
    """
    Try to click a submit button near/in the same form; fallback to Enter key.
    """
    # Prefer button within the same form, if we can locate it
    submit_xpaths = [
        ".//button[@type='submit']",
        ".//input[@type='submit']",
        ".//button[normalize-space()='Login' or normalize-space()='Log in' or normalize-space()='Sign in']",
        ".//input[@type='button' and (contains(@value,'Login') or contains(@value,'Log in') or contains(@value,'Sign in'))]"
    ]
    scopes = []
    if within is not None:
        scopes.append(within)
    scopes.append(ctx)  # global fallback

    for scope in scopes:
        for xp in submit_xpaths:
            try:
                el = scope.find_element(By.XPATH, xp)
                if el.is_displayed() and el.is_enabled():
                    wait.until(EC.element_to_be_clickable(el)).click()
                    logging.info("Clicked submit via xpath: %s", xp)
                    return True
            except Exception:
                continue
    # Final fallback: press Enter in password field
    try:
        pwd = scope.find_element(By.CSS_SELECTOR, "input[type='password']")
        pwd.send_keys(Keys.RETURN)
        logging.info("Submitted by pressing Enter in password field.")
        return True
    except Exception:
        return False

# ----------------- Run test -----------------
opts = Options()
# Optional: start maximized to avoid hidden/cropped buttons
opts.add_argument("--start-maximized")

driver = webdriver.Chrome(options=opts)
driver.set_page_load_timeout(60)

try:
    driver.get(url)
    wait_for_page_ready(driver)
    wait = WebDriverWait(driver, TIMEOUT)

    # 1) Click a "Login" entrypoint if required (nav link / button / modal opener)
    try_click_login_entrypoint(driver, wait)

    # 2) If the form is inside an iframe, switch into it
    switched = switch_into_iframe_if_needed(driver)
    ctx = driver  # either main doc or the iframe context

    # 3) Find fields
    username_el = find_username_field(ctx, wait)
    password_el = find_password_field(ctx, wait)

    if not username_el or not password_el:
        # If we switched into an iframe but couldn't find fields, go back and try again
        if switched:
            driver.switch_to.default_content()
            switched = switch_into_iframe_if_needed(driver)
            ctx = driver
            username_el = find_username_field(ctx, wait)
            password_el = find_password_field(ctx, wait)

    if not username_el or not password_el:
        raise NoSuchElementException("Could not locate username and/or password fields.")

    # 4) Fill credentials
    username_el.clear(); username_el.send_keys(USERNAME)
    password_el.clear(); password_el.send_keys(PASSWORD)
    logging.info("Filled credentials.")

    # 5) Submit: prefer submit button within the same form if possible
    login_form = None
    try:
        login_form = username_el.find_element(By.XPATH, "ancestor::form[1]")
    except Exception:
        pass

    if not click_login_submit(ctx, wait, within=login_form):
        raise Exception("Unable to submit login (no clickable submit found).")

    logging.info("Clicked login submit.")

    # 6) Optional: handle JS alert (if your page shows one)
    try:
        WebDriverWait(driver, 2).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        logging.info("Alert text: %s", alert.text)
        alert.accept()
        logging.info("Accepted alert.")
    except TimeoutException:
        pass

    # 7) Basic post-submit sanity check (customize for your app)
    #    Try any of these checks depending on your page behavior:
    #    - URL changed
    #    - Login form disappeared
    #    - A Dashboard/Welcome heading appears
    url_after = driver.current_url
    logging.info("After submit, current URL: %s", url_after)

    # Consider it success if login form disappears or we see a common post-login marker
    form_gone = False
    try:
        form_gone = WebDriverWait(driver, 3).until(
            EC.invisibility_of_element_located((By.XPATH, "//input[@type='password']"))
        )
    except TimeoutException:
        form_gone = False

    if form_gone:
        logging.info("Login form is no longer visible. Likely success (or redirect).")
    else:
        # As a generic positive signal, look for a common heading
        possible_post_login = driver.find_elements(
            By.XPATH,
            "//h1[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'welcome')]"
            " | //h2[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'dashboard')]"
        )
        if possible_post_login:
            logging.info("Found a likely post-login heading. Success.")
        else:
            logging.info("Could not confirm post-login state. Check application logic/logs.")

except Exception as e:
    logging.error("Login test failed: %s", e)
    try:
        driver.save_screenshot("login_failure.png")
        logging.info("Saved screenshot: login_failure.png")
    except Exception:
        pass
finally:
    time.sleep(3)
    driver.quit()

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = get_logger()

    def click_element(self, locator):
        self.logger.info(f"Clicking on element: {locator}")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        
        try:
            # ניסיון ראשון: קליק רגיל של סלניום
            element.click()
        except Exception as e:
            # אם משהו מסתיר את האלמנט, נתפוס את השגיאה
            self.logger.warning(f"Normal click failed (might be covered by an alert). Using JS click. Error: {str(e).splitlines()[0]}")
            
            # 1. גלילה חכמה לאלמנט כך שיהיה במרכז המסך ולא יוסתר על ידי כותרות עליונות
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            
            # 2. קליק כוחני דרך JavaScript שעוקף התראות צפות
            self.driver.execute_script("arguments[0].click();", element)

    def enter_text(self, locator, text):
        # מסתירים סיסמאות בלוגים מטעמי אבטחה
        log_text = "***" if "password" in locator[1].lower() else text
        self.logger.info(f"Entering text '{log_text}' into element: {locator}")
        
        element = self.wait.until(EC.presence_of_element_located(locator))
        element.clear()
        element.send_keys(text)
        
    def is_element_visible(self, locator):
        self.logger.info(f"Checking visibility of element: {locator}")
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except:
            self.logger.warning(f"Element {locator} is not visible.")
            return False
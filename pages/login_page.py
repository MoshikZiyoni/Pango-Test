from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    def login_if_needed(self, username, password, base_url):
        self.logger.info(f"Navigating to {base_url} for login check")
        self.driver.get(base_url)
        
        if "login" in self.driver.current_url:
            self.logger.info("Login page detected. Proceeding with login.")
            self.enter_text(self.USERNAME_INPUT, username)
            self.enter_text(self.PASSWORD_INPUT, password)
            
            # 1. שומרים את ה-URL *לפני* שלוחצים על הכפתור
            old_url = self.driver.current_url 
            
            self.click_element(self.LOGIN_BTN)
            
            # 2. אומרים לסלניום להמתין שה-URL ישתנה מה-URL הישן ששמרנו
            self.logger.info("Waiting for URL to change from login page...")
            self.wait.until(EC.url_changes(old_url))
            self.logger.info("Login successful, URL changed.")


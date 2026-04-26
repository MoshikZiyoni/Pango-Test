from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class DashboardPage(BasePage):
    # Locators
    CAR_PLATE_INPUT = (By.ID, "car_plate")
    SLOT_INPUT = (By.ID, "slot")
    START_PARKING_BTN = (By.ID, "submit")

    def wait_for_dashboard_to_load(self):
        self.logger.info("Waiting for dashboard to load...")
        self.wait.until(EC.visibility_of_element_located(self.CAR_PLATE_INPUT))

    def start_parking(self, plate, slot):
        self.wait_for_dashboard_to_load()
        self.logger.info(f"Starting parking for car {plate} in slot {slot}")
        self.enter_text(self.CAR_PLATE_INPUT, plate)
        self.enter_text(self.SLOT_INPUT, slot)
        self.click_element(self.START_PARKING_BTN)

    def is_car_parked(self, plate):
        locator = (By.XPATH, f"//td[text()='{plate}']")
        parked = self.is_element_visible(locator)
        self.logger.info(f"Car {plate} parked status: {parked}")
        return parked

    def end_parking(self, plate):
        self.logger.info(f"Ending parking for car {plate}")
        locator = (By.XPATH, f"//td[text()='{plate}']/following-sibling::td//button[contains(text(), 'סיים')]")
        self.click_element(locator)

    def get_alert_text(self):
        locator = (By.CSS_SELECTOR, "div.alert")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def get_plate_error_message(self):
        # מושך את הודעת השגיאה שמופיעה מתחת לשדה המספר
        locator = (By.ID, "plate-error")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text
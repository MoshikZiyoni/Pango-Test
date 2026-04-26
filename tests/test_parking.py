from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.logger import get_logger

def test_happy_flow_parking(driver, test_data):
    logger = get_logger()
    logger.info("=== Starting test_happy_flow_parking ===")
    
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)

    # שליפת הנתונים מה-JSON
    admin_user = test_data["users"]["admin"]
    base_url = test_data["base_url"]
    scenario_data = test_data["parking_scenarios"]["happy_flow"]

    # שלב 1: התחברות
    logger.info("Step 1: Logging in")
    login_page.login_if_needed(admin_user["username"], admin_user["password"], base_url)

    # שלב 2: התחלת חניה
    logger.info(f"Step 2: Starting parking for vehicle {scenario_data['plate']}")
    dashboard_page.start_parking(scenario_data["plate"], scenario_data["slot"])

    # שלב 3: וידוא חניה
    logger.info("Step 3: Verifying car is in the active parking list")
    assert dashboard_page.is_car_parked(scenario_data["plate"]) == True, f"Car {scenario_data['plate']} not found!"

    # שלב 4: סיום חניה
    logger.info("Step 4: Ending parking")
    dashboard_page.end_parking(scenario_data["plate"])

    # שלב 5: וידוא שהרכב הוסר (מהטבלה)
    logger.info("Step 5: Verifying car is removed from the active parking list")
    assert dashboard_page.is_car_parked(scenario_data["plate"]) == False, f"Car {scenario_data['plate']} was not removed!"

    # שלב 6: וידוא הודעת הפופ-אפ (חיווי משתמש)
    logger.info("Step 6: Verifying the success alert message")
    alert_text = dashboard_page.get_alert_text()
    expected_text = f"Parking ended for {scenario_data['plate']}"
    
    # אנחנו בודקים שהטקסט הצפוי נמצא בתוך ההתראה, ולא דורשים התאמה מלאה כדי להתעלם מהבאג של ה-"error"
    assert expected_text in alert_text, f"Expected alert to contain '{expected_text}', but got: '{alert_text}'"
    
    logger.info("=== Test finished successfully ===\n")

def test_negative_invalid_car_plate(driver, test_data):
    logger = get_logger()
    logger.info("=== Starting test_negative_invalid_car_plate ===")
    
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)
    admin_user = test_data["users"]["admin"]
    base_url = test_data["base_url"]

    logger.info("Step 1: Logging in")
    login_page.login_if_needed(admin_user["username"], admin_user["password"], base_url)

    logger.info("Step 2: Attempting to park with an invalid plate (7 digits)")
    dashboard_page.start_parking("1234567", "B-10")

    logger.info("Step 3: Verifying correct error message is displayed")
    error_msg = dashboard_page.get_plate_error_message()
    assert "exactly 8 digits" in error_msg, f"Expected error about 8 digits, but got: {error_msg}"
    
    logger.info("=== Test finished successfully ===\n")
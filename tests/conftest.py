import pytest
import json
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.logger import get_logger

# -- ה-driver fixture שלך (ללא שינוי) --
@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

# -- Fixture חדש לקריאת הנתונים --
@pytest.fixture(scope="session")
def test_data():
    logger = get_logger()
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'test_data.json')
    try:
        with open(data_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            logger.info("Test data loaded successfully from JSON.")
            return data
    except Exception as e:
        logger.error(f"Failed to load test data: {e}")
        raise e
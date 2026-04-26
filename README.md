# 🚗 Parking Manager Automation Framework

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-green.svg)
![Pytest](https://img.shields.io/badge/Pytest-Testing-yellow.svg)

This repository contains the test automation suite for the Pango Parking Manager application. 
The focus of this project is on code quality, architecture, and maintainability.

## ⚙️ How to Run

### 1. Prerequisites
*   Python 3.11+
*   Docker Desktop (running the `doringber/parking-manager:3.1.0` image on port 5000)
*   Chrome Browser installed

### 2. Installation
Clone this repository and set up your virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt
```

### 3. Execution
Run the test suite using pytest. The framework will automatically handle the login process and browser lifecycle:
```bash
# Run all tests with verbose output
pytest tests/test_parking.py -v
```
All logs will be saved automatically in the `logs/` directory.

---

## 🏗️ Explanation of Choices

**Why these scenarios?**
I chose to automate the core **End-to-End Happy Flow** (Login -> Park -> Verify -> End -> Verify Removal) and one **Negative Validation Flow** (Invalid License Plate). These represent the most critical paths for a user interacting with the system. If the Happy Flow breaks, the application is fundamentally unusable.

**Code Clarity & Structure (POM)**
The framework strictly follows the **Page Object Model (POM)**. 
*   **`tests/`:** Contains only test logic and assertions.
*   **`pages/`:** Contains all UI interactions, element locators, and page-specific actions.
This separation ensures that if the UI changes, we only need to update the locators in one place.

**Stability & Reliability**
*   **No `time.sleep()`:** The framework relies entirely on Explicit Waits (`WebDriverWait`) to dynamically wait for elements to be visible or clickable. This makes tests execute as fast as possible without being flaky.
*   **Data-Driven:** Test data (credentials, URLs, car plates) is fully separated from the code and injected via `data/test_data.json`.
*   **Resilient Interactions:** Handled UI overlay issues (like Bootstrap alerts blocking clicks) by implementing fallback mechanisms (Selenium click with a JavaScript `.click()` fallback) instead of hardcoding waits.

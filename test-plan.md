# 📋 Parking Lot Domain - Test Plan

## 1. 🎯 Testing Approach & Strategy
My testing strategy was **Risk-Based**, focusing primarily on the core business logic (parking state, billing) and system security. I started with **Exploratory Testing** to understand the system's behavior and bypass frontend constraints to test the actual backend APIs. 

### Backend & API Validation Testing
During exploration, I bypassed the UI to test the backend's resilience directly:
*   **API Validation Bypass (`/start`):** Attempted to send alphabetical characters in the `car_plate` field via console `fetch` requests. The backend successfully blocked this, proving validation exists server-side.
*   **Type Routing & Error Handling (`/end/<id>`):** Attempted to inject SQL payloads and strings into the ID parameter. The server gracefully returned a `404 Not Found` without crashing.
*   **Race Condition (Checkout):** Sent 10 concurrent requests to end the same parking session. The system handled it securely without double-billing.

Given the solid backend routing, I focused my automated testing on the **"Happy Flow"** to ensure the main functionality works flawlessly, while documenting the severe security and logical flaws found during manual exploration.

---

## 2. 🧪 Key Test Cases
1.  **End-to-End Happy Flow (Automated):** Login ➔ Start Parking with valid data ➔ Verify car is listed ➔ End Parking ➔ Verify car is removed.
2.  **Negative Validation (Automated):** Attempt to start parking with an invalid license plate length (e.g., 7 digits) and verify the UI error message.
3.  **Race Condition Check (Manual):** Attempt to park two different cars in the exact same slot simultaneously. 
4.  **Security / XSS Injection (Manual):** Input `<script>` tags into user creation fields to verify input sanitization.
5.  **Data Isolation & Case Sensitivity (Manual):** Attempt to create duplicate administrative users using varying cases (e.g., `admin` vs `Admin`).

---

## 3. 🐛 Top 5 Identified Bugs (Prioritized by Impact)

🔴 **1. [CRITICAL] Arbitrary File Upload (Security)**
> The `image` field in the "Start Parking" form lacks backend file-type validation. An attacker can upload malicious scripts (e.g., `.php`, `.sh`) instead of images, leading to a potential Remote Code Execution (RCE).

🔴 **2. [CRITICAL] Stored XSS in User Management (Security)**
> The system allows user creation with JavaScript payloads (e.g., `<script>alert("bug")</script>`) as the username. This payload is stored in the DB and executes when the Users list is rendered, exposing the system to session hijacking.

🟠 **3. [HIGH] Resource Conflict / Missing Business Logic**
> The system allows multiple different vehicles to be parked in the exact same `Slot` concurrently. This breaks the core business logic of physical parking lot constraints.

🟠 **4. [HIGH] Case Sensitivity Vulnerability**
> The system allows the creation of a user named `Admin` even if `admin` already exists. This lacks uniqueness enforcement and opens the door for impersonation or accidental privilege escalation.

🟡 **5. [MEDIUM] Silent Failure on Empty User Creation**
> Submitting the user creation form with empty spaces fails to create the user in the backend (expected behavior), but provides zero UI feedback or error messages to the client (Silent Failure).
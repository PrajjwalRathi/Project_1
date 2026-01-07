# QA Automation Framework: E2E & Load Testing

## 📌 Overview
This repository contains a scalable Test Automation Framework.
* **E2E Testing:** Playwright (Python) using Page Object Model (POM).
* **Load Testing:** Locust targeting REST APIs.
* **AI Tool Used:** Gemini (Google) was used to scaffold the architecture and generate test scenarios.

## 🛠 Tech Stack
* **Language:** Python 3.10+
* **Framework:** Playwright + Pytest
* **Load Testing:** Locust
* **Reporting:** Pytest-HTML

## 📂 Project Structure
```text
project-root/
├── test/              # E2E Test Cases
├── pages/              # Page Object Model classes
├── fixtures/           # Test Data (JSON)
├── utils/              # Helpers & Constants
├── load_tests/         # Locust scripts
├── reports/            # Test Reports (HTML/Screenshots)
└── playwright.config.ts / pytest.ini
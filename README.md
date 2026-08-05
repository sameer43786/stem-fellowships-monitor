# 🎓 Automated STEM Scholarship & Research Opportunity Monitor

An automated web scraper and search bot designed to monitor global academic portals for fully funded STEM visiting research fellowships, summer scholarships, and short-term training programs.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-Automated-2088FF?style=flat&logo=githubactions&logoColor=white)

## ✨ Key Features

* **Deep Web Search:** Automatically queries research indexes using `duckduckgo-search` to target fully funded roles with stipends.
* **Portal Scraping:** Directly checks targeted university scholarship portals (e.g., CERN, University of Waikato).
* **Zero Duplication:** Tracks previously alerted opportunities in `seen_urls.txt`, auto-committed back to the repository via GitHub Actions.
* **Mobile Push Alerts:** Uses `ntfy` for instant push notifications to mobile devices upon finding new matches.
* **Serverless Execution:** Completely autonomous—runs weekly using GitHub Actions cron schedules with zero hosting costs.

  ### 🚀 New Features Added

* **Continuous Integration (CI) & Automated Testing:** Integrated a robust CI pipeline using GitHub Actions and `pytest`. Before any web scraping occurs, the code must pass a suite of automated unit tests validating the core keyword-extraction logic. If a test fails, the pipeline intentionally halts to protect the production environment, ensuring high code reliability and automated Quality Assurance (QA).
* **Modular Software Architecture:** Refactored the core data-validation logic into a standalone, strictly testable Python function (`is_valid_opportunity`). This separation of concerns adheres to software engineering best practices and makes the codebase highly maintainable.

## 🛠 Tech Stack

* **Language:** Python
* **Scraping & Search:** BeautifulSoup4, Requests, DuckDuckGo Search API
* **Automation:** GitHub Actions
* **Notification System:** ntfy.sh REST API

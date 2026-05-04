# Paylocity-Job-Scraper-Automation
A Python Scrapy spider to extract dynamic job data from Paylocity using Regex and JSON parsing.
# Dynamic Job Scraper for Paylocity

A professional-grade Python Scrapy spider designed to extract job data from the Paylocity Recruiting Portal. This project demonstrates advanced web scraping techniques, including handling JavaScript-rendered content and multi-page data passing.

## Key Features
- **Dynamic Data Extraction:** Extracts hidden JSON data from `<script>` tags using Regex.
- **Backpack Logic (Meta):** Seamlessly passes data between the list page and detail page using Scrapy's `meta` parameter.
- **Clean Architecture:** Separates parsing logic for better maintainability.
- **Export Ready:** Generates clean output in CSV, JSON, or XML formats.

## Technical Stack
- **Language:** Python 3.x
- **Framework:** [Scrapy](https://scrapy.org/)
- **Parsing:** XPath & Regular Expressions (Regex)

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/Paylocity-Job-Scraper.git](https://github.com/your-username/Paylocity-Job-Scraper.git)
   cd Paylocity-Job-Scraper
# Install Dependency 
pip install -r requirements.txt
# How to Run
scrapy crawl playlo -o data.csv
# Problem Solving
Standard HTML parsing fails on Paylocity because job data is loaded via window.pageData.

The Solution: I implemented a Regex-based parser to isolate the JSON string and converted it into a Python dictionary for reliable data extraction.

The Challenge: Capturing full job descriptions required visiting nested URLs. I used Scrapy's Request with callback and meta to merge data from both pages into a single record.
# License
This project is open-source and available under the MIT License.

Developed by Jahanzaib Tariq

Computer Science Professional & Educator

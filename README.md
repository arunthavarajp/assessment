Web Scraping Business Articles (Indian Express)

This project demonstrates web scraping with Python and storing extracted data in a SQLite database inside a Dockerized environment.

The script scrapes Business articles (/business/ links) from the Indian Express homepage
 and saves details (title, author, publication date, content) into a local SQLite database.

📂 Project Structure
task2/
│
├─ scraper.py              # Python scraper code
├─ requirements.txt        # Python dependencies
├─ Dockerfile              # Docker image build file
├─ docker-compose.yaml     # Optional: run via docker-compose
├─ data/                   # Mounted folder for SQLite DB output

⚙️ Technologies Used

Python 3.10

BeautifulSoup4 → for web scraping

Requests → for HTTP requests

SQLite → for storing scraped data

Docker → to containerize the application

🏗️ Setup & Run Instructions
1. Clone the repository / copy files locally
cd task2

2. Build Docker Image
docker build -t indianexpress_scraper .

3. Run the Scraper
# PowerShell (Windows)
docker run --rm -v ${PWD}/data:/app/data indianexpress_scraper

# OR use absolute path if needed
docker run --rm -v C:\Users\arunt\OneDrive\Desktop\task2\data:/app/data indianexpress_scraper


This will scrape the Indian Express homepage and create a SQLite database:

data/indian_express_articles.db

Output

Database file: indian_express_articles.db

Table name: articles

Schema:

Column	Type	Description
id	INT	Primary Key (Auto Increment)
title	TEXT	Title of the article
author	TEXT	Author name (if available, else NULL)
publication_date	TEXT	Date of publication (if available)
content	TEXT	Full body/content of the article
How to View the Data
Option 1: Using Python
import sqlite3

db = "data/indian_express_articles.db"
conn = sqlite3.connect(db)
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM articles;")
print("Total articles:", cursor.fetchone()[0])

cursor.execute("SELECT id, title, author, publication_date FROM articles LIMIT 5;")
for row in cursor.fetchall():
    print(row)

conn.close()

Option 2: Using DB Browser for SQLite

Download DB Browser for SQLite

Open data/indian_express_articles.db

Browse the articles table to see the extracted content

Features

Scrapes latest Business articles from homepage

Extracts Title, Author, Date, Content

Stores data in SQLite database

Fully Dockerized for portability

Supports volume mapping to persist data locally

🚀 Example Run
Total 33 business articles stored in database '/app/data/indian_express_articles.db'.

📌 Notes for Recruiters

This task demonstrates:

Web scraping using BeautifulSoup

Data storage in SQLite

Error handling for missing fields/HTTP requests

Containerization with Docker for reproducibility

The project is production-ready and can be extended for other categories or websites.
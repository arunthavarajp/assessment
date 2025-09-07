import requests
from bs4 import BeautifulSoup
import sqlite3
import os

# Ensure the data folder exists
os.makedirs("/app/data", exist_ok=True)

# Database path inside the container (mapped to local folder via Docker)
db_name = "/app/data/indian_express_articles.db"

# Function to create the SQLite database schema
def create_schema(db):
    conn = sqlite3.connect(db)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            publication_date TEXT,
            content TEXT
        )
    ''')
    conn.commit()
    conn.close()

# Function to store an article in the database
def store_article(db, title, author, publication_date, content):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO articles (title, author, publication_date, content)
            VALUES (?, ?, ?, ?)
        """, (title, author, publication_date, content))
        conn.commit()
    except sqlite3.Error as e:
        print(f"Error storing article: {e}")
    finally:
        conn.close()

# Function to extract articles from Indian Express homepage
def extract_articles():
    url = 'https://indianexpress.com/'
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching homepage: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    business_articles = []

    # Find all links containing /business/
    for link in soup.find_all('a', href=True):
        if '/business/' in link['href']:
            article_url = link['href']

            # Fetch full article page
            try:
                art_resp = requests.get(article_url, timeout=10)
                art_resp.raise_for_status()
                art_soup = BeautifulSoup(art_resp.text, 'html.parser')

                # Extract title
                title_tag = art_soup.find('h1')
                title = title_tag.get_text(strip=True) if title_tag else 'No Title'

                # Extract author
                author_tag = art_soup.find('span', class_='author')
                author = author_tag.get_text(strip=True) if author_tag else None

                # Extract publication date
                date_tag = art_soup.find('span', class_='date')
                publication_date = date_tag.get_text(strip=True) if date_tag else None

                # Extract article content
                content_tags = art_soup.find_all('div', class_='article-content') or art_soup.find_all('p')
                content = ' '.join([p.get_text(strip=True) for p in content_tags]) if content_tags else 'No Content'

                business_articles.append({
                    'title': title,
                    'author': author,
                    'publication_date': publication_date,
                    'content': content
                })

            except requests.RequestException as e:
                print(f"Error fetching article {article_url}: {e}")
                continue

    return business_articles

# Main function
def main():
    create_schema(db_name)
    articles = extract_articles()

    for article in articles:
        store_article(db_name, article['title'], article['author'], article['publication_date'], article['content'])

    print(f"Total {len(articles)} business articles stored in database '{db_name}'.")

if __name__ == "__main__":
    main()

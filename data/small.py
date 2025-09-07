import sqlite3

db_path = r"C:\Users\arunt\OneDrive\Desktop\task2\data\indian_express_articles.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# List all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables:", cursor.fetchall())

# Show first 5 articles
cursor.execute("SELECT id, title, author, publication_date FROM articles LIMIT 5;")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()

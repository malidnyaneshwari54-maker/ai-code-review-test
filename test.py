import sqlite3

username = "admin"
password = "admin123456"

conn = sqlite3.connect("test.db")
query = "SELECT * FROM users WHERE username='" + username + "'"
cursor = conn.cursor()
cursor.execute(query)

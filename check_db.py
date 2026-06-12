import sqlite3

db = sqlite3.connect("bot.db")
cur = db.cursor()

cur.execute("SELECT id, status FROM deals ORDER BY id DESC LIMIT 10")

for row in cur.fetchall():
    print(row)

db.close()
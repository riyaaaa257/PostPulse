"""Finds which post formats and posting times get the most engagement."""
import csv, sqlite3, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

path = sys.argv[1] if len(sys.argv) > 1 else "posts.csv"

db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE posts (post_id INTEGER, format TEXT, hour INTEGER,
    reach INTEGER, likes INTEGER, comments INTEGER, saves INTEGER, shares INTEGER)""")
with open(path, newline="") as f:
    rows = [tuple(r.values()) for r in csv.DictReader(f)]
db.executemany("INSERT INTO posts VALUES (?,?,?,?,?,?,?,?)", rows)

# Engagement rate = all interactions divided by reach
RATE = "ROUND(100.0 * SUM(likes + comments + saves + shares) / SUM(reach), 2)"

def report(column):
    return db.execute(f"""SELECT {column}, COUNT(*), {RATE} AS rate
        FROM posts GROUP BY {column} ORDER BY rate DESC""").fetchall()

for column in ("format", "hour"):
    print(f"\nEngagement by {column}")
    for name, count, rate in report(column):
        print(f"  {name}: {rate}% ({count} posts)")

print("\nTop 5 posts")
for post_id, fmt, rate in db.execute("""SELECT post_id, format,
        ROUND(100.0 * (likes + comments + saves + shares) / reach, 2) AS rate
        FROM posts ORDER BY rate DESC LIMIT 5"""):
    print(f"  #{post_id} {fmt}: {rate}%")

data = report("format")
plt.bar([d[0] for d in data], [d[2] for d in data], color="#1f3a5f")
plt.title("Engagement rate by format")
plt.ylabel("Engagement rate (%)")
plt.savefig("engagement.png", dpi=150)
print("\nChart saved as engagement.png")

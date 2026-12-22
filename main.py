import csv
import sqlite3
database = sqlite3.connect("users.db")

print("Database connected successfully!")
cursor = database.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")

print("Users table created successfully!")
with open("problem_3_csv_sqlite/users.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)

        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (row["name"], row["email"])
        )

database.commit()

print("User records inserted successfully!")

# Display stored records
cursor.execute("SELECT * FROM users")
records = cursor.fetchall()

print("\nUsers stored in database:")
for record in records:
    print(record)

database.close()
print("Database connection closed.")
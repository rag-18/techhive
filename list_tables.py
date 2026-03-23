import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

# Fetch all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("\nTables in the database:")
for table in tables:
    table_name = table[0]
    print(f"\n📌 Table: {table_name}")

    # Fetch and display column names for each table
    cursor.execute(f"PRAGMA table_info({table_name});")
    columns = cursor.fetchall()

    print("   📌 Attributes (Columns):")
    for col in columns:
        print(f"   - {col[1]} ({col[2]})")  # col[1] = column name, col[2] = data type

conn.close()
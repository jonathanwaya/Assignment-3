import sqlite3

# Step 1: Connect to database (creates file if it doesn't exist)
conn = sqlite3.connect("mydata.db")

# Step 2: Create a cursor to execute SQL commands
cursor = conn.cursor()

# Step 3: Create a table
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")

# Step 4: Insert data
cursor.execute("INSERT INTO users (name) VALUES (?)", ("JONATHAN",))

# Step 5: Commit changes
conn.commit()

# Step 6: Query dataS
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())

# Step 7: Close connection
conn.close()
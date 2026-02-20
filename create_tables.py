import sqlite3

conn = sqlite3.connect("assistflow.db")
cursor = conn.cursor()

# Create tickets table (if not exists)
cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT,
    status TEXT,
    predicted_queue TEXT,
    predicted_priority TEXT,
    sla_status TEXT,
    handler TEXT,
    ai_response TEXT,
    human_summary TEXT,
    human_suggested_solution TEXT,
    final_response TEXT
)
""")

# Create metrics table
cursor.execute("""
CREATE TABLE IF NOT EXISTS metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    total_tickets INTEGER,
    ai_resolved INTEGER,
    human_resolved INTEGER,
    escalated INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Tables created successfully.")
import sqlite3


def initialize_database(db_path="assistflow.db"):

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        body TEXT,
        status TEXT DEFAULT 'NEW',

        predicted_queue TEXT,
        predicted_priority TEXT,
        sla_status TEXT,
        handler TEXT,

        ai_draft_response TEXT,
        human_summary TEXT,
        human_suggested_solution TEXT,
        final_response TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    cursor.execute("""
    ALTER TABLE tickets ADD COLUMN queue_model_version TEXT
    """)

    cursor.execute("""
    ALTER TABLE tickets ADD COLUMN state TEXT DEFAULT 'NEW'
    """)

    conn.commit()
    conn.close()

    print("Database initialized successfully.")


if __name__ == "__main__":
    initialize_database()
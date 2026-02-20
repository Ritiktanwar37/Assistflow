import sqlite3


def insert_test_ticket():

    conn = sqlite3.connect("assistflow.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tickets (subject, body, status)
        VALUES (?, ?, ?)
    """, (
        "Payment failure",
        "Payments are failing with error 502 after deployment.",
        "NEW"
    ))
    cursor.execute("""
INSERT INTO tickets (body, status)
VALUES (?, ?)
""", ("Payment gateway failing after deployment", "NEW"))   

    conn.commit()
    conn.close()

    print("Test ticket inserted.")





if __name__ == "__main__":
    insert_test_ticket()
import sqlite3
from typing import List, Optional


class TicketRepository:

    def __init__(self, db_path: str = "assistflow.db"):
        self.db_path = db_path

    # -----------------------------
    # Create Ticket
    # -----------------------------
    def create_ticket(self, subject: str, body: str) -> int:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO tickets (subject, body, status)
            VALUES (?, ?, 'NEW')
        """, (subject, body))

        ticket_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return ticket_id

    # -----------------------------
    # Get Ticket By ID
    # -----------------------------
    def get_ticket(self, ticket_id: int) -> Optional[dict]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM tickets WHERE id=?", (ticket_id,))
        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        return {
            "id": row[0],
            "subject": row[1],
            "body": row[2],
            "status": row[3]
        }

    # -----------------------------
    # Get All Tickets
    # -----------------------------
    def get_all_tickets(self) -> List[dict]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM tickets")
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "id": row[0],
                "subject": row[1],
                "body": row[2],
                "status": row[3]
            }
            for row in rows
        ]

    # -----------------------------
    # Get Tickets By Status
    # -----------------------------
    def get_tickets_by_status(self, status: str) -> List[dict]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM tickets WHERE status=?", (status,))
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "id": row[0],
                "subject": row[1],
                "body": row[2],
                "status": row[3]
            }
            for row in rows
        ]

    # -----------------------------
    # Metrics (Basic Version)
    # -----------------------------
    def get_metrics(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM tickets")
        total = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM tickets WHERE handler='AI'")
        ai_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM tickets WHERE handler='HUMAN'")
        human_count = cursor.fetchone()[0]

        conn.close()

        return {
            "total_tickets": total,
            "ai_handled": ai_count,
            "human_handled": human_count
        }
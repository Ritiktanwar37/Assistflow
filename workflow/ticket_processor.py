import sqlite3
from ml.workflow.orchestrator import WorkflowOrchestrator


class TicketProcessor:

    def __init__(self, db_path="assistflow.db"):
        self.db_path = db_path
        self.orchestrator = WorkflowOrchestrator(db_path)

    def process_new_tickets(self):

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Fetch NEW tickets
        cursor.execute("""
            SELECT id, subject, body
            FROM tickets
            WHERE status='NEW'
        """)

        tickets = cursor.fetchall()

        if not tickets:
            print("No NEW tickets found.")
            conn.close()
            return

        print(f"Processing {len(tickets)} new tickets...")

        for ticket in tickets:

            ticket_id, subject, body = ticket
            full_text = f"{subject} {body}"

            print(f"\nProcessing Ticket ID: {ticket_id}")

            # Set to PROCESSING first
            cursor.execute("""
                UPDATE tickets
                SET status='PROCESSING'
                WHERE id=?
            """, (ticket_id,))
            conn.commit()

            # Run full workflow
            result = self.orchestrator.process_ticket(ticket_id, full_text)

            print("FULL RESULT:", result)
            print("RESULT KEYS:", result.keys())

            print("Handler:", result["handler"])
            print("New Status Stored in DB")

        conn.close()
        print("\nProcessing complete.")


if __name__ == "__main__":
    processor = TicketProcessor()
    processor.process_new_tickets()
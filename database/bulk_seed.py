import sqlite3
import random

DB_PATH = "assistflow.db"


queues = [
    "Technical Support",
    "Billing",
    "Sales and Pre-Sales",
    "Account Management"
]

subjects = [
    "Payment failed after update",
    "Unable to login",
    "System throwing error 502",
    "Request for enterprise pricing",
    "Invoice mismatch issue",
    "Feature request for dashboard",
    "Password reset not working",
    "Refund not received",
    "API integration failing",
    "Subscription cancellation issue"
]

bodies = [
    "The system is showing unexpected errors after the latest deployment.",
    "I am unable to access my account even after resetting password.",
    "Payments are failing with error 502 after system update.",
    "We would like a demo of your enterprise plan.",
    "The invoice amount does not match our agreement.",
    "Dashboard needs export functionality urgently.",
    "Password reset link is expired immediately.",
    "Refund was promised but not received yet.",
    "API calls are returning 403 forbidden.",
    "We want to cancel subscription effective immediately."
]


def seed_bulk_tickets(n=200):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    for _ in range(n):

        subject = random.choice(subjects)
        body = random.choice(bodies)

        cursor.execute("""
            INSERT INTO tickets (subject, body, status)
            VALUES (?, ?, 'NEW')
        """, (subject, body))

    conn.commit()
    conn.close()

    print(f"{n} tickets inserted successfully.")


if __name__ == "__main__":
    seed_bulk_tickets(300)
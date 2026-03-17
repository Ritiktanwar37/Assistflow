import sqlite3
from ml.inference.decision_engine import DecisionEngine


class WorkflowOrchestrator:

    def __init__(self, db_path="assistflow.db"):
        self.engine = DecisionEngine()
        self.db_path = db_path

    # ---------------------------------------------------
    # PROCESS TICKET
    # ---------------------------------------------------
    def process_ticket(self, ticket_id, text):

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            result = self.engine.process_ticket(text)

            # ---------------------------------------------------
            # CASE 1️⃣ AI HANDLES
            # ---------------------------------------------------
            if result["handler"] == "AI":

                cursor.execute("""
                    UPDATE tickets
                    SET status='AI_DRAFT_READY',
                        predicted_queue=?,
                        predicted_priority=?,
                        sla_status=?,
                        handler=?,
                        ai_draft_response=?
                    WHERE id=?
                """, (
                    result["predicted_queue"],
                    result["predicted_priority"],
                    result["sla_status"],
                    result["handler"],
                    result["llm_response"]["customer_response"],
                    ticket_id
                ))

            # ---------------------------------------------------
            # CASE 2️⃣ HUMAN REVIEW REQUIRED
            # ---------------------------------------------------
            elif result["handler"] == "HUMAN":

                cursor.execute("""
                    UPDATE tickets
                    SET status='WAITING_FOR_HUMAN_REVIEW',
                        predicted_queue=?,
                        predicted_priority=?,
                        sla_status=?,
                        handler=?,
                        human_summary=?,
                        human_suggested_solution=?
                    WHERE id=?
                """, (
                    result["predicted_queue"],
                    result["predicted_priority"],
                    result["sla_status"],
                    result["handler"],
                    result["llm_response"]["summary"],
                    result["llm_response"]["suggested_solution"],
                    ticket_id
                ))

            conn.commit()
            return result

        except Exception as e:

            # ---------------------------------------------------
            # ERROR STATE
            # ---------------------------------------------------
            cursor.execute("""
                UPDATE tickets
                SET status='ERROR'
                WHERE id=?
            """, (ticket_id,))

            conn.commit()

            return {
                "error": str(e),
                "ticket_id": ticket_id
            }

        finally:
            conn.close()

    # ---------------------------------------------------
    # FINALIZE TICKET (HUMAN CLICK SEND)
    # ---------------------------------------------------
    def finalize_ticket(self, ticket_id, final_response):

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE tickets
            SET status='RESOLVED',
                final_response=?
            WHERE id=?
        """, (final_response, ticket_id))

        conn.commit()
        conn.close()

        return {
            "ticket_id": ticket_id,
            "status": "RESOLVED"
        }
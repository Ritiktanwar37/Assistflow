import pandas as pd
from ml.inference.model_loader import load_queue_model, load_priority_model
from rag.rag_pipeline import RAGPipeline
from ml.inference.sla_engine import SLAEngine
from datetime import datetime
from ml.inference.state_machine import TicketStateMachine
from ml.inference.handler_engine import HandlerEngine

class DecisionEngine:

    def __init__(self):
        self.queue_model, self.queue_version = load_queue_model()
        self.priority_model, self.priority_version = load_priority_model()
        self.rag = RAGPipeline()
        self.sla_engine = SLAEngine()
        self.handler_engine = HandlerEngine()
        self.state_machine = TicketStateMachine()
        

    def process_ticket(self, text: str):
        print("RUNNING NEW VERSION OF DECISION ENGINE")

        # Always initialize safely
        queue_proba = 0.0
        priority_proba = 0.0

        # Step 1 — Predict Queue
        queue_pred = self.queue_model.predict([text])[0]

        if hasattr(self.queue_model, "predict_proba"):
            queue_proba = float(
                max(self.queue_model.predict_proba([text])[0])
            )

        # Step 2 — Predict Priority
        input_df = pd.DataFrame({
            "text": [text],
            "queue": [queue_pred]
        })

        priority_pred = self.priority_model.predict(input_df)[0]

        if hasattr(self.priority_model, "predict_proba"):
            priority_proba = float(
                max(self.priority_model.predict_proba(input_df)[0])
            )

        created_at = datetime.now()

        deadline = self.sla_engine.calculate_deadline(
            queue_pred,
            priority_pred,
            created_at
        )

        sla_status = self.sla_engine.get_sla_status(
            deadline,
            datetime.now()
        )

        handler = self.handler_engine.assign_handler(
            priority_pred,
            sla_status,
            queue_proba,
            priority_proba
        )

        state = self.state_machine.determine_state(
            handler,
            sla_status
        )

        llm_response = self.rag.generate_response(text, queue_pred)

        return {
            "predicted_queue": queue_pred,
            "queue_confidence": round(queue_proba, 3),
            "predicted_priority": priority_pred,
            "priority_confidence": round(priority_proba, 3),
            "sla_deadline": deadline.isoformat(),
            "sla_status": sla_status,
            "llm_response": llm_response,
            "handler": handler,
            "state": state,
        }

# if __name__ == "__main__":

#     engine = DecisionEngine()

#     ticket = "Payment gateway failing after deployment"

#     result = engine.process_ticket(ticket)

#     print(result)        

# if __name__ == "__main__":
#     engine = DecisionEngine()
#     result = engine.process_ticket("Payment gateway failing after deployment")
#     print(result)

if __name__ == "__main__":

    engine = DecisionEngine()

    test_ticket = "Payment gateway failing after system deployment"

    result = engine.process_ticket(test_ticket)

    print("\n===== Decision Engine Output =====")
    for key, value in result.items():
        print(f"{key}: {value}")
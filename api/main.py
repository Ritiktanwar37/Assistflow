from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from ml.workflow.orchestrator import WorkflowOrchestrator
from database.ticket_repository import TicketRepository

app = FastAPI(title="AssistFlow API")

orchestrator = WorkflowOrchestrator()
repo = TicketRepository()


# -----------------------------
# Request Models
# -----------------------------

class TicketCreate(BaseModel):
    subject: str
    body: str


class FinalizeRequest(BaseModel):
    final_response: str


# -----------------------------
# Create Ticket
# -----------------------------

@app.post("/tickets")
def create_ticket(ticket: TicketCreate):
    ticket_id = repo.create_ticket(ticket.subject, ticket.body)
    return {"ticket_id": ticket_id, "status": "NEW"}


# -----------------------------
# Process Ticket
# -----------------------------

@app.post("/tickets/{ticket_id}/process")
def process_ticket(ticket_id: int):
    ticket = repo.get_ticket(ticket_id)

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    result = orchestrator.process_ticket(ticket_id)

    return result


# -----------------------------
# Finalize Ticket
# -----------------------------

@app.post("/tickets/{ticket_id}/finalize")
def finalize_ticket(ticket_id: int, request: FinalizeRequest):
    result = orchestrator.finalize_ticket(ticket_id, request.final_response)
    return result


# -----------------------------
# Get Tickets
# -----------------------------

@app.get("/tickets")
def get_tickets(status: str = None):
    if status:
        return repo.get_tickets_by_status(status)
    return repo.get_all_tickets()


# -----------------------------
# Metrics
# -----------------------------

@app.get("/metrics")
def get_metrics():
    return repo.get_metrics()
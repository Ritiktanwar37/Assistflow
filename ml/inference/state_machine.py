class TicketStateMachine:

    def __init__(self):
        pass

    def determine_state(self, handler, sla_status):

        # Escalation condition
        if sla_status == "BREACHED":
            return "ESCALATED"

        if handler == "AI":
            return "AUTO_RESOLVED"

        if handler == "HUMAN":
            return "WAITING_FOR_HUMAN"

        return "NEW"
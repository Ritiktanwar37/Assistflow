import yaml


with open("configs/config.yaml", "r") as f:
    config = yaml.safe_load(f)


class HandlerEngine:

    def __init__(self):
        self.rules = config["handler_rules"]
        self.conf_threshold = self.rules["confidence_threshold"]
        self.auto_priorities = set(
            p.lower() for p in self.rules["auto_handle_priorities"]
        )
        self.force_human_priorities = set(
            p.lower() for p in self.rules["force_human_priorities"]
        )
        self.escalate_on_breached = self.rules.get(
            "escalate_on_breached", True
        )

    def assign_handler(
        self,
        priority,
        sla_status,
        queue_confidence,
        priority_confidence
    ):
        """
        Decide whether AI or HUMAN should handle the ticket.
        """

        # ✅ Safe fallback (no scoping bugs now)
        if queue_confidence is None:
            queue_confidence = 1.0

        if priority_confidence is None:
            priority_confidence = 1.0

        priority = priority.lower()

        # 1️⃣ Force HUMAN priorities
        if priority in self.force_human_priorities:
            return "HUMAN"

        # 2️⃣ Escalate if SLA breached
        if self.escalate_on_breached and sla_status == "BREACHED":
            return "HUMAN"

        # 3️⃣ Low model confidence → HUMAN
        if queue_confidence < self.conf_threshold:
            return "HUMAN"

        if priority_confidence < self.conf_threshold:
            return "HUMAN"

        # 4️⃣ Auto-handle allowed priorities
        if priority in self.auto_priorities:
            return "AI"

        # Default fallback
        return "HUMAN"
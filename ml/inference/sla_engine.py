import yaml
from datetime import datetime, timedelta


with open("configs/config.yaml", "r") as f:
    config = yaml.safe_load(f)


class SLAEngine:

    def __init__(self):
        self.sla_rules = config["sla_rules"]

    def calculate_deadline(self, queue: str, priority: str, created_at: datetime):

        # Normalize keys
        queue = queue.strip()
        priority = priority.lower().strip()

        if queue not in self.sla_rules:
            print(f"Warning: No SLA defined for {queue}, using default.")
            queue = "General Inquiry"

        if priority not in self.sla_rules[queue]:
            print(f"Warning: No SLA defined for {priority} in {queue}, using default.")
            priority = "medium"

        hours = self.sla_rules[queue][priority]

        deadline = created_at + timedelta(hours=hours)

        return deadline

    def get_sla_status(self, deadline: datetime, current_time: datetime):

        if current_time > deadline:
            return "BREACHED"

        time_remaining = (deadline - current_time).total_seconds() / 3600

        if time_remaining <= 2:
            return "AT_RISK"

        return "ON_TRACK"
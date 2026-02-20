import sqlite3
from datetime import datetime


class MetricsTracker:

    def __init__(self, db_path="assistflow.db"):
        self.db_path = db_path
        self.total_processed = 0
        self.ai_handled = 0
        self.human_handled = 0
        self.sla_breached = 0
        self.cache_hits = 0
        self.cache_misses = 0

    def log_ticket(self, handler, sla_status):
        self.total_processed += 1

        if handler == "AI":
            self.ai_handled += 1
        else:
            self.human_handled += 1

        if sla_status == "BREACHED":
            self.sla_breached += 1

    def log_cache_hit(self):
        self.cache_hits += 1

    def log_cache_miss(self):
        self.cache_misses += 1

    def report(self):

        automation_rate = (
            self.ai_handled / self.total_processed
            if self.total_processed else 0
        )

        cache_hit_rate = (
            self.cache_hits / (self.cache_hits + self.cache_misses)
            if (self.cache_hits + self.cache_misses) else 0
        )

        report = {
            "total_processed": self.total_processed,
            "ai_handled": self.ai_handled,
            "human_handled": self.human_handled,
            "sla_breached": self.sla_breached,
            "automation_rate": round(automation_rate, 2),
            "cache_hit_rate": round(cache_hit_rate, 2)
        }

        self._persist(report)

        return report

    def _persist(self, report):

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO metrics (
                total_processed,
                ai_handled,
                human_handled,
                sla_breached,
                automation_rate,
                cache_hit_rate
            ) VALUES (?, ?, ?, ?, ?, ?)
        """, (
            report["total_processed"],
            report["ai_handled"],
            report["human_handled"],
            report["sla_breached"],
            report["automation_rate"],
            report["cache_hit_rate"]
        ))

        conn.commit()
        conn.close()
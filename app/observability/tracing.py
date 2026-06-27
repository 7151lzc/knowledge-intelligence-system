import time
import uuid


class TraceManager:

    def __init__(self, query: str):

        self.trace_id = str(uuid.uuid4())

        self.query = query

        self.start_time = time.time()

        self.steps = {}

    def mark(self, step_name: str):

        self.steps[step_name] = time.time()

    def build(self):

        result = {
            "trace_id": self.trace_id,
            "query": self.query,
            "total_ms": round(
                (time.time() - self.start_time) * 1000,
                2
            )
        }

        previous = self.start_time

        for step, timestamp in self.steps.items():

            result[f"{step}_ms"] = round(
                (timestamp - previous) * 1000,
                2
            )

            previous = timestamp

        return result
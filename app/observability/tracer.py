import time
import uuid

class Tracer:
    def __init__(self):
        self.trace = {}

    def start(self, query: str):
        self.trace = {
            "trace_id": str(uuid.uuid4()),
            "query": query,
            "timing": {}
        }
        self._start_time = time.time()
        return self.trace["trace_id"]

    def mark(self, key: str):
        self.trace["timing"][key] = time.time() - self._start_time

    def end(self):
        self.trace["total_ms"] = time.time() - self._start_time
        return self.trace
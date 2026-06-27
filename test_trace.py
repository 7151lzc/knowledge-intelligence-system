import time

from app.observability.tracing import TraceManager


trace = TraceManager(
    query="什么是RAG"
)

time.sleep(0.1)

trace.mark("embedding")

time.sleep(0.2)

trace.mark("retrieve")

time.sleep(0.3)

trace.mark("llm")

print(trace.build())
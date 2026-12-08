import time
import psutil
import requests

URL = "http://127.0.0.1:8000/"
TARGET_PID = int(input("Введи PID процесу manage.py: "))
proc = psutil.Process(TARGET_PID)

proc.cpu_percent(interval=None)
io_before = proc.io_counters()
start = time.perf_counter()

latencies = []
statuses = {}
for _ in range(100):
    t0 = time.perf_counter()
    r = requests.get(URL, timeout=10)
    latencies.append((time.perf_counter() - t0) * 1000)
    statuses[r.status_code] = statuses.get(r.status_code, 0) + 1

elapsed = time.perf_counter() - start
cpu = proc.cpu_percent(interval=None)
mem_mb = proc.memory_info().rss / (1024 * 1024)
io_after = proc.io_counters()

print(f"Statuses: {statuses}")
print(f"Requests: 100 | Total time: {elapsed:.2f}s | RPS: {100/elapsed:.1f}")
print(f"Latency avg: {sum(latencies)/len(latencies):.2f} ms | max: {max(latencies):.2f} ms")
print(f"CPU usage: {cpu:.1f}% | RAM (RSS): {mem_mb:.2f} MB")
print(
    f"I/O Read: {(io_after.read_bytes - io_before.read_bytes)/1024:.1f} KB | "
    f"Write: {(io_after.write_bytes - io_before.write_bytes)/1024:.1f} KB"
)

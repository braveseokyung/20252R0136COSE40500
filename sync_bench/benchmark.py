from sync_runner import run_sync
import asyncio
from async_runner import run_async

N_TASKS = 5

print("===== Benchmark =====")

sync_time = run_sync(N_TASKS)
async_time = asyncio.run(run_async(N_TASKS))

print("---------------------")
print(f"Sync  Time : {sync_time:.2f}s")
print(f"Async Time : {async_time:.2f}s")
print(f"Speedup    : {sync_time / async_time:.2f}x")
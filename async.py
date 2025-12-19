import asyncio
import time

async def io_task(task_id, delay=1):
    print(f"[ASYNC] Task {task_id} start")
    await asyncio.sleep(delay)  # non-blocking
    print(f"[ASYNC] Task {task_id} end")

async def run_async(n_tasks=5):
    start = time.time()
    tasks = [io_task(i) for i in range(n_tasks)]
    await asyncio.gather(*tasks)
    end = time.time()
    return end - start

if __name__ == "__main__":
    elapsed = asyncio.run(run_async())
    print(f"[ASYNC] Total time: {elapsed:.2f}s")
import time

def io_task(task_id, delay=1):
    print(f"[SYNC] Task {task_id} start")
    time.sleep(delay)  # I/O blocking
    print(f"[SYNC] Task {task_id} end")

def run_sync(n_tasks=5):
    start = time.time()
    for i in range(n_tasks):
        io_task(i)
    end = time.time()
    return end - start

if __name__ == "__main__":
    elapsed = run_sync()
    print(f"[SYNC] Total time: {elapsed:.2f}s")
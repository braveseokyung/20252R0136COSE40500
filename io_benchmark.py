import asyncio
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# -----------------------------
# I/O-bound task (simulated by sleep)
# -----------------------------
def io_task_blocking(delay: float) -> float:
    time.sleep(delay)
    return delay

async def io_task_async(delay: float) -> float:
    await asyncio.sleep(delay)
    return delay


def run_sync(n: int, delay: float) -> float:
    start = time.perf_counter()
    for _ in range(n):
        io_task_blocking(delay)
    return time.perf_counter() - start


def run_threading(n: int, delay: float, workers: int) -> float:
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(io_task_blocking, [delay] * n))
    return time.perf_counter() - start


def run_multiprocessing(n: int, delay: float, workers: int) -> float:
    start = time.perf_counter()
    # NOTE: process start-up cost exists, so for small tasks it can be worse.
    with ProcessPoolExecutor(max_workers=workers) as ex:
        list(ex.map(io_task_blocking, [delay] * n))
    return time.perf_counter() - start


async def run_asyncio(n: int, delay: float) -> float:
    start = time.perf_counter()
    await asyncio.gather(*[io_task_async(delay) for _ in range(n)])
    return time.perf_counter() - start



def main():
    n = 50
    delay = 0.05
    workers = 20

    print("=== I/O-bound benchmark (sleep) ===")
    print(f"n={n}, delay={delay}s, workers={workers}\n")

    t_sync = run_sync(n, delay)
    t_thread = run_threading(n, delay, workers)
    t_proc = run_multiprocessing(n, delay, workers)
    t_async = asyncio.run(run_asyncio(n, delay))

    print(f"sync           : {t_sync:.4f}s")
    print(f"threading      : {t_thread:.4f}s")
    print(f"multiprocessing: {t_proc:.4f}s")
    print(f"asyncio        : {t_async:.4f}s")

    # Rough expectation:
    # - sync ~= n*delay
    # - threading/asyncio ~= (n/workers)*delay or close to delay if fully overlapped
    # - multiprocessing may be slower than threading for tiny I/O tasks due to overhead


if __name__ == "__main__":
    main()
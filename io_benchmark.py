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

import asyncio
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# -----------------------------
# CPU-bound task (pure computation)
# -----------------------------
def cpu_task(iters: int) -> int:
    # Pure Python loop -> GIL 영향 큼
    x = 0
    for i in range(iters):
        x = (x + i) % 1_000_003
    return x


def run_sync(n: int, iters: int) -> float:
    start = time.perf_counter()
    for _ in range(n):
        cpu_task(iters)
    return time.perf_counter() - start


def run_threading(n: int, iters: int, workers: int) -> float:
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(cpu_task, [iters] * n))
    return time.perf_counter() - start


def run_multiprocessing(n: int, iters: int, workers: int) -> float:
    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as ex:
        list(ex.map(cpu_task, [iters] * n))
    return time.perf_counter() - start


async def run_asyncio(n: int, iters: int) -> float:
    """
    asyncio는 CPU-bound를 '병렬'로 만들지 못함.
    여기서는 event loop에 그냥 태스크만 올리면 결국 한 스레드에서 순차 실행됨.
    """
    start = time.perf_counter()

    async def wrapper():
        # 의도적으로 await 없이 CPU 작업 실행 -> 사실상 sync와 같음
        cpu_task(iters)

    await asyncio.gather(*[wrapper() for _ in range(n)])
    return time.perf_counter() - start


def main():
    n = 20
    iters = 8_000_00   # 머신에 따라 조절(시간 너무 길면 줄여)
    workers = 8

    print("=== CPU-bound benchmark (pure Python loop) ===")
    print(f"n={n}, iters={iters}, workers={workers}\n")

    t_sync = run_sync(n, iters)
    t_thread = run_threading(n, iters, workers)
    t_proc = run_multiprocessing(n, iters, workers)
    t_async = asyncio.run(run_asyncio(n, iters))

    print(f"sync           : {t_sync:.4f}s")
    print(f"threading      : {t_thread:.4f}s  (GIL 때문에 보통 큰 이득 없음/오히려 손해)")
    print(f"multiprocessing: {t_proc:.4f}s  (코어 수만큼 빨라질 가능성)")
    print(f"asyncio        : {t_async:.4f}s  (CPU-bound엔 도움 거의 없음)")

    # Rough expectation:
    # - threading ~= sync (or slower) because of GIL + context switching
    # - multiprocessing improves with cores, but has IPC/serialization overhead


if __name__ == "__main__":
    # Windows에서도 안전하게 돌리려면 이 가드가 필수
    main()
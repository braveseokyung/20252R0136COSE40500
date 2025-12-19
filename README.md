# Sync vs Async Benchmark

이 디렉토리는 **동기(synchronous)와 비동기(asynchronous) 실행 방식의 차이**를  
I/O-bound 작업을 기준으로 비교하기 위한 간단한 실험을 포함합니다.

---

## Experiment Setup

- 동일한 I/O 작업을 여러 번 수행
- 동기 방식: 작업을 순차적으로 실행
- 비동기 방식: asyncio 이벤트 루프를 사용해 작업을 동시에 실행

I/O 작업은 실제 네트워크 요청 대신 `sleep`으로 대기 시간을 모사합니다.

---

## Files

- `sync_runner.py`  
  동기 방식으로 I/O 작업을 순차 실행

- `async_runner.py`  
  asyncio 기반 비동기 I/O 작업 실행

- `benchmark.py`  
  두 방식을 동일한 조건에서 실행하고 총 소요 시간 측정

---

## How to Run

```bash
python benchmark.py
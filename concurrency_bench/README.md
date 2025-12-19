# Threading vs Asyncio vs Multiprocessing Benchmark

## What we measure
We compare three concurrency models on two workload types:

1) I/O-bound (simulated with `sleep`)
2) CPU-bound (pure Python loop)

## Expected conclusions

### I/O-bound
- `asyncio` and `threading` can overlap waiting time → often much faster than sync
- `multiprocessing` may be worse for tiny I/O tasks due to process overhead

### CPU-bound (pure Python)
- `threading` usually doesn't speed up due to GIL
- `multiprocessing` can speed up by using multiple CPU cores
- `asyncio` doesn't help because it doesn't create parallel CPU execution

## How to run
```bash
python io_benchmark.py
python cpu_benchmark.py
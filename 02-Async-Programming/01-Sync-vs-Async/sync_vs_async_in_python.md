# Synchronous vs. Asynchronous Programming in Python

## Core Concepts

* **Synchronous (Sync):** Tasks execute sequentially, one after another. If a task waits for an external resource (like an API response or file read), the entire program blocks and sits idle until that task finishes.
* **Asynchronous (Async):** Tasks execute concurrently on a single thread using an **event loop**. When a task hits an I/O wait, it pauses and yields control back to the event loop so other tasks can run in the meantime.

---

## Key Differences

| Feature | Synchronous (Sync) | Asynchronous (Async) |
| :--- | :--- | :--- |
| **Execution Flow** | Sequential (blocking) | Concurrent (non-blocking) |
| **Idle Time** | CPU waits during I/O operations | CPU switches to other ready tasks |
| **Concurrency Model** | Single flow per thread | Cooperative multitasking via `asyncio` |
| **Best Use Case** | CPU-bound tasks, simple scripts | I/O-bound tasks (web scraping, APIs, DBs) |
| **Syntax** | Standard `def` and `return` | `async def`, `await`, `asyncio.run()` |

---

## Code Examples

### 1. Synchronous Example (Blocking)
Each `fetch_data` call blocks execution for 2 seconds. Total runtime: **~4 seconds**.

```python
import time

def fetch_data(task_id: int) -> str:
    print(f"Task {task_id}: Starting...")
    time.sleep(2)  # Simulates a blocking I/O operation
    print(f"Task {task_id}: Finished!")
    return f"Result {task_id}"

def main():
    start = time.perf_counter()
    
    res1 = fetch_data(1)
    res2 = fetch_data(2)
    
    elapsed = time.perf_counter() - start
    print(f"Results: {[res1, res2]} | Total time: {elapsed:.2f}s")

if __name__ == "__main__":
    main()
```

### 2. Asynchronous Example (Non-Blocking)
Both tasks run concurrently on the event loop. While Task 1 awaits `asyncio.sleep(2)`, Task 2 starts immediately. Total runtime: **~2 seconds**.

```python
import asyncio
import time

async def fetch_data(task_id: int) -> str:
    print(f"Task {task_id}: Starting...")
    await asyncio.sleep(2)  # Simulates a non-blocking I/O operation
    print(f"Task {task_id}: Finished!")
    return f"Result {task_id}"

async def main():
    start = time.perf_counter()
    
    # Schedule both coroutines to run concurrently
    results = await asyncio.gather(
        fetch_data(1),
        fetch_data(2)
    )
    
    elapsed = time.perf_counter() - start
    print(f"Results: {results} | Total time: {elapsed:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())
```

---

## Core `asyncio` Building Blocks

* **`async def`:** Defines a coroutine function. Calling it returns a coroutine object rather than executing the code immediately.
* **`await`:** Pauses the execution of the current coroutine until the awaited operation completes, letting the event loop run other tasks.
* **`asyncio.run()`:** Creates an event loop, runs the top-level coroutine, and closes the loop when finished.
* **`asyncio.gather()`:** Schedules multiple awaitables concurrently and collects their return values in order.

---

## When to Choose Which?

* **Use Sync when:**
  * Performing heavy mathematical computations or data processing (**CPU-bound**).
  * Writing straightforward CLI tools or linear scripts where concurrency adds unnecessary complexity.
  * Relying on libraries that do not support `async` (e.g., standard `requests` instead of `httpx` or `aiohttp`).
* **Use Async when:**
  * Handling hundreds of network requests, database queries, or WebSockets simultaneously (**I/O-bound**).
  * Building high-throughput web backends (e.g., FastAPI).

> **Note on CPU-bound tasks:** `async` runs on a single thread, so it will **not** speed up heavy CPU calculations. For CPU-bound parallelism, use the `multiprocessing` module instead.
# Asyncio in Python

This folder corresponds to **Udemy section 18: Asyncio in Python** and follows [Threads, Processes, and Concurrency](../12_threads_concurrency/README.md). The local folder number is `13`; the course section number is `18`.

**Status: documented through example 10.** Examples 01–10 cover coroutines, asynchronous HTTP requests, executors, thread lifetimes, race conditions, and possible deadlocks. The course continues with [Pydantic](../14_pydantic/README.md), Udemy section 19.

[Main project overview](../README.md#folder-overview)

## Files covered so far

| File | What it demonstrates |
| --- | --- |
| [01_async_one.py](01_async_one.py) | One coroutine, `await asyncio.sleep(2)`, and execution with `asyncio.run()`. |
| [02_async_two.py](02_async_two.py) | Three chai coroutines scheduled together with `asyncio.gather()`. |
| [03_async_three.py](03_async_three.py) | Reusing an aiohttp client session for three concurrent HTTP requests and printing response status codes. |
| [04_thread_async.py](04_thread_async.py) | Offloading a blocking stock check to `ThreadPoolExecutor` and awaiting its result with `run_in_executor()`. |
| [05_process_async.py](05_process_async.py) | Awaiting a worker-process result with `ProcessPoolExecutor` and guarding startup on Windows. |
| [06_bgworker.py](06_bgworker.py) | Running a background daemon thread alongside an asyncio coroutine and observing program shutdown. |
| [07_daemon.py](07_daemon.py) | Starting an infinite daemon monitor and observing immediate main-program completion. |
| [08_non_daemon.py](08_non_daemon.py) | Observing how a non-daemon monitor keeps the process alive after the main code finishes. |
| [09_race_condition.py](09_race_condition.py) | Two threads updating shared stock without a lock and discussing race-condition risks. |
| [10_deadlock.py](10_deadlock.py) | Two threads acquiring locks in opposite order, creating a possible circular wait. |

Keep future numbered examples in course order. Video-progress notes remain in `documentation.txt`, maintained by the repository owner.

## Setup and running

`asyncio`, `threading`, `time`, and `concurrent.futures` are included in Python's standard library. Only example 03 needs an additional package:

```powershell
python -m pip install aiohttp
```

Use the same Python environment for installation, VS Code, and execution. The missing-module fix was verified with Python 3.15 and aiohttp 3.14.5. If Pylance still reports an unresolved import, select that environment with **Python: Select Interpreter** and reload the window if needed.

From the repository root, run one example at a time:

```powershell
python "13_async_python/01_async_one.py"
python "13_async_python/02_async_two.py"
python "13_async_python/03_async_three.py"
python "13_async_python/04_thread_async.py"
python "13_async_python/05_process_async.py"
python "13_async_python/06_bgworker.py"
python "13_async_python/07_daemon.py"
python "13_async_python/08_non_daemon.py"
python "13_async_python/09_race_condition.py"
python "13_async_python/10_deadlock.py"
```

Opening a script and pressing **Ctrl + S** also runs it through the existing Python Run on Save configuration. Output appears in the terminal; no browser server is started. These examples do not create data files or save HTTP responses to disk. Example 03 requires an internet connection.

Example 08 runs indefinitely after its main message because its non-daemon worker never finishes. Example 10 can also remain active if its workers deadlock. Stop a stalled or endless run manually before starting another example; see the explanations below.

## 01: A coroutine and asynchronous waiting

`async def brew_chai()` defines a coroutine function. Calling it produces a coroutine object; `asyncio.run(brew_chai())` runs that object using an event loop.

The function prints `Brewing chai...`, awaits `asyncio.sleep(2)`, and then prints `Chai is ready`. The asynchronous sleep suspends this coroutine while allowing the event loop to run other ready tasks. This example contains only one coroutine, so it simply demonstrates the syntax and a roughly two-second wait.

## 02: Scheduling three coroutines together

`brew(name)` prints the tea name, awaits a three-second sleep, and prints its ready message. `main()` passes Masala, Green, and Ginger coroutine objects to `asyncio.gather()` and awaits their completion.

Their waits overlap, so the example takes roughly three seconds plus overhead rather than three sequential three-second waits. `gather()` schedules the supplied coroutines and returns after they all complete successfully.

The imported `time` module is currently unused. The commented `time.sleep(3)` illustrates a blocking alternative: using it instead of `await asyncio.sleep(3)` would block the event-loop thread during each sleep and prevent the same overlap.

## 03: Concurrent HTTP requests with aiohttp

1. `urls = ["https://httpbin.org/delay/2"] * 3` creates three entries for the same two-second-delay test endpoint.
2. `async with aiohttp.ClientSession() as session:` opens one reusable HTTP client session and closes it when the block exits.
3. `fetch_url(session, url)` returns a coroutine object for each request. The variable named `tasks` currently holds those coroutine objects, not already-running `Task` instances.
4. `await asyncio.gather(*tasks)` unpacks and schedules the three coroutines, then waits for their completion.
5. Each `async with session.get(url) as response:` asynchronously obtains a response and manages its context. The function prints the URL and `response.status`.

On successful responses, the terminal prints three lines such as:

```text
Fetched https://httpbin.org/delay/2 with status 200
```

The function reports the status returned by the server, which may differ from `200`. It does not explicitly read or print the response body, call `raise_for_status()`, or save a file. Timing depends on network and server behavior; the delay in the URL is not a fixed total runtime guarantee.

The original `ModuleNotFoundError: No module named 'aiohttp'` was caused by the package being absent from the interpreter used to run the script. Installing aiohttp in that interpreter resolves the import without changing the Python code.

## 04: Running blocking work in a thread executor

[04_thread_async.py](04_thread_async.py) combines an asyncio coroutine with a normal blocking function. It simulates a stock check that waits for three seconds.

1. `check_stock(item)` is a regular function. It prints the item, blocks its calling thread with `time.sleep(3)`, and returns a stock message.
2. Inside `main()`, `asyncio.get_running_loop()` retrieves the event loop started by `asyncio.run(main())`.
3. `with ThreadPoolExecutor() as pool:` creates a managed pool of worker threads and shuts it down when the block exits.
4. `loop.run_in_executor(pool, check_stock, "Masala chai")` submits the equivalent of `check_stock("Masala chai")` to a worker thread. The function is passed without calling it directly.
5. The returned future is awaited. While this coroutine waits for its result, the event-loop thread can run other ready asynchronous tasks.
6. When the worker returns its string, `result` receives it and the coroutine prints it.

Expected terminal output:

```text
Checking Masala chai in store...
Masala chai stock: 42
```

There is roughly a three-second gap between the lines. Only one job is submitted, so the whole program still takes about three seconds plus overhead. The example demonstrates keeping blocking work off the event-loop thread; it does not demonstrate several stock checks running at once.

Calling `check_stock()` directly inside `main()` would execute its `time.sleep()` on the event-loop thread. The executor explicitly moves that blocking operation to a separate worker thread. `await` suspends the coroutine waiting for the result rather than blocking the event loop itself.

No extra package is needed for this example: `asyncio`, `time`, and `concurrent.futures` are standard-library modules. The script creates no output files.

## 05: Awaiting work in a process executor

[05_process_async.py](05_process_async.py) submits a normal function to a `ProcessPoolExecutor` and awaits its result through the running event loop.

1. `encrypt(data)` returns the input string in reverse order, prefixed with a lock emoji.
2. `asyncio.get_running_loop()` retrieves the loop running `main()`.
3. `with ProcessPoolExecutor() as pool:` manages a pool of worker processes.
4. `await loop.run_in_executor(pool, encrypt, "credit_card_1234")` runs the function in a worker process and waits for the returned string while the event loop remains available for other ready work.
5. The coroutine prints the result, and leaving the context shuts down the pool.

Expected output:

```text
🔒 4321_drac_tiderc
```

Despite its name, `encrypt()` only reverses text; it does not perform cryptographic encryption. The string is a fixed demonstration input.

Compared with example 04's worker thread, this example uses a separate process and interpreter. Only one tiny job is submitted, so the example demonstrates the API rather than a performance benefit. Pool startup and communication can cost more than reversing this short string.

The `if __name__ == "__main__":` guard keeps the top-level `asyncio.run(main())` call from running again when Windows child processes import the module. Keep this guard when using the process executor. No output files are created.

## 06: A background daemon thread alongside asyncio

[06_bgworker.py](06_bgworker.py) combines a background thread with one asynchronous task.

- `background_worker()` loops indefinitely, sleeps for one second, and prints `Logging the system health 🕰️`. This is a simulated log message; it does not measure system health or write a log file.
- `threading.Thread(target=background_worker, daemon=True).start()` starts that function as a daemon thread before the asyncio loop runs.
- `fetch_orders()` awaits a three-second asynchronous sleep, then prints `🎁 order fetched`. It simulates fetching rather than contacting an order service.
- `asyncio.run(fetch_orders())` drives the coroutine while the background thread runs independently. The worker's `time.sleep(1)` pauses its own thread rather than the event-loop thread.

A possible output is:

```text
Logging the system health 🕰️
Logging the system health 🕰️
🎁 order fetched
```

The background message count and ordering can vary; another message may appear near the three-second boundary. After the coroutine finishes and the main program exits, Python does not wait for the daemon thread's infinite loop to finish. The worker stops as the interpreter shuts down and does not continue running after the program exits.

There is no `join()` for this worker. A non-daemon thread running the same endless loop would keep the program alive after `fetch_orders()` returns. This example illustrates the lifecycle of a background daemon worker.

Examples 05–06 use only Python's standard library and require no new packages.

## 07: A daemon worker and immediate main-program exit

[07_daemon.py](07_daemon.py) starts `monitor_tea_temp()` in a thread with `daemon=True`. The worker prints `Monitoring tea temperature...`, sleeps for two seconds, and repeats indefinitely.

The main thread immediately prints `Main program done` and reaches the end of the script. There is no `join()` or asynchronous task keeping it active. Once no non-daemon threads remain, the interpreter can shut down without waiting for the monitor's loop.

The worker may print before the main message, but repeated monitoring output is not guaranteed because the main program finishes so quickly. Unlike example 06, there is no three-second coroutine to keep the program active. The worker stops during interpreter shutdown and does not continue after the program exits.

The function simulates monitoring with a printed message; it does not read an actual temperature or create a log file.

## 08: A non-daemon worker keeps the program active

[08_non_daemon.py](08_non_daemon.py) uses the same monitoring function but creates the thread without specifying `daemon=True`:

```python
t = threading.Thread(target=monitor_tea_temp)
```

A new thread inherits its creator's daemon status. Here the creator is the non-daemon main thread, so the monitor is also non-daemon.

After `Main program done` appears, the worker continues printing its monitoring message roughly every two seconds. Reaching the end of the main script does not terminate this worker: Python waits for non-daemon threads to finish, and this worker's loop has no exit condition.

Stop the run manually with **Ctrl + C** in the terminal. If it remains active, use VS Code's **Kill Terminal** control to end that run. The example does not implement a stop signal or a finite iteration count. It saves no files and does not measure real temperatures.

### Comparing worker lifetimes

| Example | Worker type | What happens when the main code finishes? |
| --- | --- | --- |
| 06 | Daemon thread alongside an asyncio coroutine. | The coroutine completes after roughly three seconds; the daemon worker does not keep the program alive afterward. |
| 07 | Daemon thread with no additional main-thread wait. | The program can exit immediately after its main message. |
| 08 | Non-daemon thread with an infinite loop. | The program remains active until the worker or its process is explicitly stopped. |

Examples 07–08 use plain threading rather than asyncio coroutines. They isolate the thread-lifecycle behavior relevant to the background-worker example. Both use only the standard-library `threading` and `time` modules.

## 09: An unsynchronized shared counter

[09_race_condition.py](09_race_condition.py) starts two threads that call `restock()`. Both update the same global `chai_stock` variable, initialized to zero.

Each worker performs 100,000 increments. The main thread starts both workers, joins them, and prints the final stock. The arithmetic target is `2 × 100,000 = 200,000`, so one possible output is:

```text
Chai stock:  200000
```

There is no lock around `chai_stock += 1`. Updating shared state involves reading the current value, computing a new value, and storing it. If two workers' updates interleave, one update can overwrite another. This is a race-condition risk: correctness depends on how operations are scheduled.

For example, two workers could both read a value of 10 and both store 11, losing one increment instead of reaching 12. This illustrates the read-modify-write problem; it does not mean the current short script must visibly fail on every interpreter or run.

Some Python versions and execution patterns may consistently produce `200000`. Repeatedly seeing the arithmetic target is not a portable guarantee that the unsynchronized update is safe. The locked counter in section 17's [example 08](../12_threads_concurrency/08_thread_lock.py) shows the explicit synchronization approach. The current example is preserved without adding that lock.

## 10: Opposite lock order and possible deadlock

[10_deadlock.py](10_deadlock.py) creates two locks and two worker threads:

| Worker | First lock | Second lock |
| --- | --- | --- |
| `task1()` | `lock_a` | `lock_b` |
| `task2()` | `lock_b` | `lock_a` |

Each worker keeps its first lock while trying to acquire the second. A deadlock can occur if `task1` holds A and `task2` holds B: each waits for the lock held by the other, and neither reaches the end of its outer `with` block to release its first lock.

A stalled run might print:

```text
Task 1 acquired lock a
Task 2 acquired lock b
```

It can then remain active without further progress. Deadlock is possible rather than guaranteed: one worker may acquire both locks, finish, and release them before the other obtains its first lock.

The code does not call `join()`, but its workers are non-daemon threads created by the main thread. They can keep the interpreter alive if they are stuck waiting. Interrupt the run with **Ctrl + C**; if it remains active, stop it with VS Code's **Kill Terminal** control.

A prevention strategy is to acquire multiple locks in the same order everywhere, such as A followed by B in both functions. The supplied Python example retains the opposing order to illustrate the problem.

### Race condition versus deadlock

- **Race condition:** the outcome of shared updates depends on the execution order, potentially producing an incorrect value.
- **Deadlock:** workers cannot make progress because they are waiting for resources held by one another.

Examples 09–10 use only `threading`, require no additional packages, and create no output files.

## Relationship to section 17

Asyncio coordinates these coroutines in one event-loop thread. A coroutine yields control at an asynchronous wait so another ready task can make progress. It does not automatically create a separate thread or process for each coroutine. Examples 04–05 explicitly submit functions to thread and process executors, while example 06 adds a background daemon thread. Examples 07–10 use plain threading to explore daemon/non-daemon lifetimes, unsynchronized updates, and lock ordering.

This makes asynchronous HTTP waiting useful for overlapping requests. CPU-heavy Python loops or blocking calls executed directly inside a coroutine occupy the event-loop thread; adding `async def` alone does not make them run in parallel on multiple CPU cores.

## Useful links and package sources

- [Python asyncio documentation](https://docs.python.org/3/library/asyncio.html): the standard-library overview and entry point for the official guides.
- [run_in_executor reference](https://docs.python.org/3/library/asyncio-eventloop.html#asyncio.loop.run_in_executor): submitting work to thread or process executors and awaiting results in examples 04–05.
- [ThreadPoolExecutor reference](https://docs.python.org/3/library/concurrent.futures.html#threadpoolexecutor): managed worker threads from the standard library.
- [ProcessPoolExecutor reference](https://docs.python.org/3/library/concurrent.futures.html#processpoolexecutor): worker processes used in example 05.
- [Daemon thread reference](https://docs.python.org/3/library/threading.html#threading.Thread.daemon): inherited daemon status and shutdown behavior compared in examples 06–08.
- [Lock objects](https://docs.python.org/3/library/threading.html#lock-objects): acquiring locks, waiting, and releasing them, relevant to examples 09–10.
- [Shared global mutations and thread safety](https://docs.python.org/3/faq/library.html#what-kinds-of-global-value-mutation-are-thread-safe): background on shared updates and synchronization for example 09.
- [The `__main__` environment](https://docs.python.org/3/library/__main__.html): the startup guard used by the process-pool example.
- [aiohttp client quickstart](https://docs.aiohttp.org/en/stable/client_quickstart.html): sessions, HTTP requests, and asynchronous response handling.
- [aiohttp documentation](https://docs.aiohttp.org/en/stable/): the HTTP library's official website and reference.
- [aiohttp — GitHub](https://github.com/aio-libs/aiohttp): official source repository for the additional package used in example 03.
- [CPython — GitHub](https://github.com/python/cpython): Python's reference implementation, including `asyncio`, `threading`, and `concurrent.futures`.
- [httpbin](https://httpbin.org/): the HTTP test service used by example 03.

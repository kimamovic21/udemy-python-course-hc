# Asyncio in Python

This folder corresponds to **Udemy section 18: Asyncio in Python** and follows [Threads, Processes, and Concurrency](../12_threads_concurrency/README.md). The local folder number is `13`; the course section number is `18`.

**Status: in progress — current course section.** Examples 01–03 introduce coroutines, asynchronous waiting, concurrent coroutine scheduling, and HTTP requests with aiohttp.

[Main project overview](../README.md#folder-overview)

## Files covered so far

| File | What it demonstrates |
| --- | --- |
| [01_async_one.py](01_async_one.py) | One coroutine, `await asyncio.sleep(2)`, and execution with `asyncio.run()`. |
| [02_async_two.py](02_async_two.py) | Three chai coroutines scheduled together with `asyncio.gather()`. |
| [03_async_three.py](03_async_three.py) | Reusing an aiohttp client session for three concurrent HTTP requests and printing response status codes. |

Keep future numbered examples in course order. Video-progress notes remain in `documentation.txt`, maintained by the repository owner.

## Setup and running

`asyncio` is included in Python's standard library. Only example 03 needs an additional package:

```powershell
python -m pip install aiohttp
```

Use the same Python environment for installation, VS Code, and execution. The missing-module fix was verified with Python 3.15 and aiohttp 3.14.5. If Pylance still reports an unresolved import, select that environment with **Python: Select Interpreter** and reload the window if needed.

From the repository root, run one example at a time:

```powershell
python "13_async_python/01_async_one.py"
python "13_async_python/02_async_two.py"
python "13_async_python/03_async_three.py"
```

Opening a script and pressing **Ctrl + S** also runs it through the existing Python Run on Save configuration. Output appears in the terminal; no browser server is started. These examples do not create data files or save HTTP responses to disk. Example 03 requires an internet connection.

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

## Relationship to section 17

In these examples, asyncio coordinates coroutines in one event-loop thread. A coroutine yields control at an asynchronous wait so another ready task can make progress. It does not automatically create a separate thread or process for each coroutine.

This makes asynchronous HTTP waiting useful for overlapping requests. CPU-heavy Python loops or blocking calls still occupy the event-loop thread; adding `async def` alone does not make them run in parallel on multiple CPU cores.

## Useful links and package sources

- [Python asyncio documentation](https://docs.python.org/3/library/asyncio.html): the standard-library overview and entry point for the official guides.
- [aiohttp client quickstart](https://docs.aiohttp.org/en/stable/client_quickstart.html): sessions, HTTP requests, and asynchronous response handling.
- [aiohttp documentation](https://docs.aiohttp.org/en/stable/): the HTTP library's official website and reference.
- [aiohttp — GitHub](https://github.com/aio-libs/aiohttp): official source repository for the additional package used in example 03.
- [CPython — GitHub](https://github.com/python/cpython): Python's reference implementation, including the standard-library `asyncio` module.
- [httpbin](https://httpbin.org/): the HTTP test service used by example 03.

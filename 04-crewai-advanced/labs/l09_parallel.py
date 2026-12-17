"""Compare sequential vs bounded parallel execution of independent Crews."""

import asyncio
from time import perf_counter

from .common import PracticeLLM, make_crew


async def batch(jobs, concurrency=2, timeout=5.0):
    if concurrency < 1 or timeout <= 0:
        raise ValueError("Positive concurrency and timeout required")
    gate = asyncio.Semaphore(concurrency)
    active = peak = 0

    async def one(label, delay, answer):
        nonlocal active, peak
        async with gate:
            active += 1
            peak = max(peak, active)
            try:
                # Har job ka apna Crew. Mutable task state share nahi karni.
                model = PracticeLLM(model="offline", response=answer)
                crew = make_crew(label, f"Report this verified fact {answer}", model)
                async with asyncio.timeout(timeout):
                    # Dataset fetch ka async wait simulate karo. time.sleep() event loop rok deta.
                    await asyncio.sleep(delay)
                    result = await crew.akickoff()
                    return result.raw
            except TimeoutError:
                # Partial results policy. Unrelated jobs ko continue karne do.
                return "TIMEOUT"
            finally:
                active -= 1

    start = perf_counter()
    async with asyncio.TaskGroup() as group:
        pending = {k: group.create_task(one(k, *args)) for k, args in jobs.items()}
    return {
        "results": {name: t.result() for name, t in pending.items()},
        "peak": peak,
        "seconds": round(perf_counter() - start, 3),
    }


async def demo():
    jobs = {
        "Skills": (0.35, "Python"),
        "Location": (0.35, "Bhopal"),
        "Duration": (0.35, "6 months"),
    }
    print("Serial", await batch(jobs, concurrency=1))
    print("Parallel", await batch(jobs, concurrency=3))
    print(
        "Timeout", await batch({"slow": (2, "late"), "fast": (0.01, "ok")}, timeout=0.5)
    )


if __name__ == "__main__":
    asyncio.run(demo())

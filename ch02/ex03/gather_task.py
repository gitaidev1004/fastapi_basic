# ch02_ex03_gather_task.py
import asyncio

async def work(i):
    await asyncio.sleep(1)
    return i * i

async def main():
    results = await asyncio.gather(*(work(i) for i in range(5)))
    print("gather results:", results)

    task = asyncio.create_task(work(10))
    task.add_done_callback(lambda t: print("task done:", t.result()))
    await asyncio.sleep(2)

if __name__ == "__main__":
    asyncio.run(main())

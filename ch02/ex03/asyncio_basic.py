# ch02_ex03_asyncio_basic.py
import asyncio

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    await say_after(1, "hello")
    await say_after(1, "world")

if __name__ == "__main__":
    asyncio.run(main())

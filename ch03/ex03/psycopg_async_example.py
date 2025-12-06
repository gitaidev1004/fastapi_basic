import asyncio
import psycopg
DSN = "postgresql://fastapi_user:fastapi_pass@127.0.0.1:5432/company"

async def async_example():
    aconn = await psycopg.AsyncConnection.connect(DSN)
    async with aconn:
        async with aconn.cursor() as cur:
            await cur.execute("SELECT version();")
            row = await cur.fetchone()
            print("Postgres version (async):", row)

if __name__ == "__main__":
    asyncio.run(async_example())
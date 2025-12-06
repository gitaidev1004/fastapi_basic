import asyncio
import psycopg
DSN = "postgresql://fastapi_user:fastapi_pass@127.0.0.1:5432/company"

async def async_crud():
    aconn = await psycopg.AsyncConnection.connect(DSN)
    async with aconn:
        async with aconn.cursor() as cur:
            await cur.execute("INSERT INTO posts (title, content) VALUES (%s, %s) RETURNING id;", ("Async Title","Async Content"))
            new_id = await cur.fetchone()
            print("Inserted (async) id:", new_id[0])

            await cur.execute("SELECT id, title FROM posts WHERE id = %s;", (new_id[0],))
            row = await cur.fetchone()
            print("Selected (async):", row)

            await cur.execute("UPDATE posts SET title = %s, updated_at = now() WHERE id = %s;", ("Async New Title", new_id[0]))
            await aconn.commit()

            await cur.execute("DELETE FROM posts WHERE id = %s;", (new_id[0],))
            await aconn.commit()

if __name__ == "__main__":
    asyncio.run(async_crud())
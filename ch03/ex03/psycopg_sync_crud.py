import psycopg
DSN = "dbname=company user=fastapi_user password=fastapi_pass host=127.0.0.1 port=5432"

def sync_crud():
    with psycopg.connect(DSN) as conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO posts (title, content) VALUES (%s, %s) RETURNING id;", ("Title 1","Content 1"))
            new_id = cur.fetchone()[0]
            print("Inserted id:", new_id)

            cur.execute("SELECT id, title FROM posts WHERE id = %s;", (new_id,))
            print("Selected:", cur.fetchone())

            cur.execute("UPDATE posts SET title = %s, updated_at = now() WHERE id = %s;", ("New Title", new_id))
            conn.commit()

            cur.execute("DELETE FROM posts WHERE id = %s;", (new_id,))
            conn.commit()

if __name__ == "__main__":
    sync_crud()
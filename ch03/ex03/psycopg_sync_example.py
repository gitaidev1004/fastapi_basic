import psycopg
DSN = "dbname=company user=fastapi_user password=fastapi_pass host=127.0.0.1 port=5432"

def sync_example():
    with psycopg.connect(DSN) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            version = cur.fetchone()
            print("Postgres version:", version)

if __name__ == "__main__":
    sync_example()
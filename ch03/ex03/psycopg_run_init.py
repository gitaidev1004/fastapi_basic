import psycopg
DSN = "dbname=company user=fastapi_user password=fastapi_pass host=127.0.0.1 port=5432"

def run_init():
    with psycopg.connect(DSN) as conn:
        with conn.cursor() as cur:
            with open("sql/init.sql", "r") as f:
                cur.execute(f.read())
    print("init.sql applied")

if __name__ == "__main__":
    run_init()
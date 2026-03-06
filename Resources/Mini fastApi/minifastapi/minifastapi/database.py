import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="minifastapi_db",
        user="postgres",
        password="yourpassword"
    )

def execute_query(query, values=None, fetch=False):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(query, values)

    data = None
    if fetch:
        data = cursor.fetchall()

    conn.commit()
    cursor.close()
    conn.close()

    return data
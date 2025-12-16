
from app.database import get_redshift_connection
def extract_redshift(sql: str):
    conn = get_redshift_connection()
    cur = conn.cursor()
    cur.execute(sql)
    cols = [c[0] for c in cur.description]
    rows = [dict(zip(cols, r)) for r in cur.fetchall()]
    cur.close(); conn.close()
    return rows

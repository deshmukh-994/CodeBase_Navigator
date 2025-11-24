from .connection import Connection

def fetch_user_by_id(user_id: int) -> dict | None:
    conn = Connection()
    res = conn.execute(f"SELECT * FROM users WHERE id={user_id}")
    conn.close()
    # We just return a fake record for testing
    return {"id": user_id, "raw": res}

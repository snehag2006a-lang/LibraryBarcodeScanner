from configs.db import cursor

def get_dashboard_stats():
    cursor.execute("SELECT COUNT(*) AS total FROM books")
    total = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS available FROM books WHERE available=1")
    available = cursor.fetchone()["available"]

    cursor.execute("SELECT COUNT(*) AS issued FROM books WHERE available=0")
    issued = cursor.fetchone()["issued"]

    return {
        "total": total,
        "available": available,
        "issued": issued
    }

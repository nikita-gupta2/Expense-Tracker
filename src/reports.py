from database import get_connection

def total_expenses():
    """Return total money spent."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    conn.close()
    return total if total else 0


def total_by_category():
    """Return spending grouped by category."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """)

    results = cursor.fetchall()
    conn.close()
    return results


def monthly_expenses():
    """Return sum of expenses by month."""
    conn = get_connection()
    cursor = conn.cursor()

    
    cursor.execute("""
        SELECT SUBSTR(date, 1, 7) AS month, SUM(amount)
        FROM expenses
        GROUP BY month
        ORDER BY month
    """)

    results = cursor.fetchall()
    conn.close()
    return results


def daily_expenses():
    """Return sum of expenses by each day."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT date, SUM(amount)
        FROM expenses
        GROUP BY date
        ORDER BY date
    """)

    results = cursor.fetchall()
    conn.close()
    return results

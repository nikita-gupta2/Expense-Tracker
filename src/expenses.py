from database import get_connection

def add_expense(date, category, description, amount):
    """Insert a new expense row."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses (date, category, description, amount)
        VALUES (?, ?, ?, ?)
    """, (date, category, description, amount))

    conn.commit()
    conn.close()


def get_all_expenses():
    """Return all expenses as a list of tuples."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows


def get_expenses_by_category(category):
    """Return all expenses for one category."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM expenses
        WHERE category = ?
        ORDER BY date DESC
    """, (category,))

    rows = cursor.fetchall()
    conn.close()
    return rows


def delete_expense(expense_id):
    """Delete expense by ID."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))

    conn.commit()
    conn.close()


def update_expense(expense_id, date, category, description, amount):
    """Update an expense row."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET date = ?, category = ?, description = ?, amount = ?
        WHERE id = ?
    """, (date, category, description, amount, expense_id))

    conn.commit()
    conn.close()

def filter_expenses(start_date=None, end_date=None, category=None, min_amount=None, max_amount=None):
    """Return filtered expenses based on optional criteria."""
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM expenses WHERE 1=1"
    params = []

    if start_date:
        query += " AND date >= ?"
        params.append(start_date)
    if end_date:
        query += " AND date <= ?"
        params.append(end_date)
    if category:
        query += " AND category = ?"
        params.append(category)
    if min_amount:
        query += " AND amount >= ?"
        params.append(min_amount)
    if max_amount:
        query += " AND amount <= ?"
        params.append(max_amount)

    query += " ORDER BY date"

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return rows


import sqlite3

with sqlite3.connect("../db/lesson.db") as conn:
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()
# ---------------- TASK 1 ------------------------
    # Task 1: total price of the first 5 orders
    print("Task 1: Total price of the first 5 orders")
    cursor.execute("""
        SELECT o.order_id,
               SUM(p.price * li.quantity) AS total_price
        FROM orders AS o
        JOIN line_items AS li ON o.order_id = li.order_id
        JOIN products AS p ON li.product_id = p.product_id
        GROUP BY o.order_id
        ORDER BY o.order_id
        LIMIT 5
    """)
    for order_id, total_price in cursor.fetchall():
        print(f"Order {order_id}: ${total_price:.2f}")


# ---------- Task 2: Understanding Subqueries---------------
    print("\n Average order price per customer: ")
    cursor.execute("""
        SELECT c.customer_name,
                AVG(order_totals.total_price) AS average_total_price
        FROM customers AS c
        LEFT JOIN (
            SELECT o.customer_id AS customer_id_b,
                    SUM(p.price * li.quantity) AS total_price
            FROM orders AS o
            JOIN line_items AS li ON o.order_id = li.order_id
            JOIN products AS p ON li.product_id = p.product_id
            GROUP BY o.order_id
        ) AS order_totals
        ON c.customer_id = order_totals.customer_id_b
        GROUP BY c.customer_id
    """)
    for row in cursor.fetchall():
        print(row)


# ------------ TASK 3 --------------------
    print("\nTask 3: New order for Perez and Sons")
    order_id = None
    # Lookups
    cursor.execute(
        "SELECT customer_id FROM customers WHERE customer_name = ?",
        ("Perez and Sons",),
    )
    customer = cursor.fetchone()

    cursor.execute(
        "SELECT employee_id FROM employees WHERE first_name = ? AND last_name = ?",
        ("Miranda", "Harris"),
    )
    employee = cursor.fetchone()

    cursor.execute(
        "SELECT product_id FROM products ORDER BY price, product_id LIMIT 5"
    )
    product_ids = [row[0] for row in cursor.fetchall()]

    # Insert statement
    if customer is None or employee is None or len(product_ids) < 5:
            print("Could not find the customer, the employee or 5 products.")
    else:
        try:
            # Order and line items in one transaction
            cursor.execute(
                """INSERT INTO orders (customer_id, employee_id, date)
                    VALUES (?, ?, date('now'))
                    RETURNING order_id""",
                (customer[0], employee[0]),
            )
            order_id = cursor.fetchone()[0]

            cursor.executemany(
                "INSERT INTO line_items (order_id, product_id, quantity) VALUES (?, ?, ?)",
                [(order_id, product_id, 10) for product_id in product_ids],
            )

            conn.commit()
            print(f"Created order {order_id}.")
        except sqlite3.Error as e:
                conn.rollback()
                print(f"Order not created, all changes undone: {e}")
                order_id = None

# checking for new records
    print("\n Show the new order")
    if order_id is not None:
        cursor.execute(
            """SELECT li.line_item_id, li.quantity, p.product_name
                FROM line_items AS li
                JOIN products AS p ON li.product_id = p.product_id
                WHERE li.order_id = ?""",
            (order_id,),
        )
        for row in cursor.fetchall():
            print(row)


# ------------------ TASK 4 ------------------
    cursor.execute(
     """SELECT e.employee_id, e.first_name, e.last_name, COUNT(o.order_id) AS order_count
        FROM employees e
        JOIN orders o ON e.employee_id = o.employee_id
        GROUP BY e.employee_id,e.first_name, e.last_name
        HAVING COUNT(o.order_id) > 5;
    """
    )
    for row in cursor.fetchall():
        print(row)

conn.close()
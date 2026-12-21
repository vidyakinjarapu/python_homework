import sqlite3

def add_publisher(cursor, pub_name):
    try:
        cursor.execute("INSERT INTO publishers (pub_name) VALUES (?)", (pub_name,))
    except sqlite3.IntegrityError:
        print(f"Publisher '{pub_name}' is already in the database.")

def add_magazine(cursor, mag_name, pub_name):
    cursor.execute("SELECT pub_id FROM publishers WHERE pub_name = ?", (pub_name,))
    row = cursor.fetchone()
    if row is None:
        print(f"There is no publisher named '{pub_name}'.")
        return
    try:
        cursor.execute(
            "INSERT INTO magazines (mag_name, pub_id) VALUES (?, ?)",
            (mag_name, row[0]),
        )
    except sqlite3.IntegrityError:
        print(f"Magazine '{mag_name}' is already in the database.")

def add_subscriber(cursor, name, address):
    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
        (name, address),
    )
    if cursor.fetchone():
        print(f"Subscriber '{name}' at '{address}' is already in the database.")
        return
    try:
        cursor.execute(
            "INSERT INTO subscribers (name, address) VALUES (?, ?)", (name, address)
        )
    except sqlite3.IntegrityError as e:
        print(f"Could not add subscriber '{name}': {e}")

def add_subscription(cursor, name, address, mag_name, expiration_date):
    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
        (name, address),
    )
    subscriber = cursor.fetchone()
    cursor.execute("SELECT mag_id FROM magazines WHERE mag_name = ?", (mag_name,))
    magazine = cursor.fetchone()
    if subscriber is None or magazine is None:
        print(f"Subscriber '{name}' or magazine '{mag_name}' was not found.")
        return

    cursor.execute(
        "SELECT sub_id FROM subscriptions WHERE subscriber_id = ? AND mag_id = ?",
        (subscriber[0], magazine[0]),
    )
    if cursor.fetchone():
        print(f"'{name}' already subscribes to '{mag_name}'.")
        return
    try:
        cursor.execute(
            """INSERT INTO subscriptions (subscriber_id, mag_id, expiration_date)
               VALUES (?, ?, ?)""",
            (subscriber[0], magazine[0], expiration_date),
        )
    except sqlite3.IntegrityError as e:
        print(f"Could not add subscription: {e}")


try:
    with sqlite3.connect("../db/magazines.db") as conn:
        conn.execute("PRAGMA foreign_keys = 1")
        print("Magazines database is created and connected successfully.")

    # ----------------- Task 2: Define Database Structure -----------------

        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Publishers (
            pub_id INTEGER PRIMARY KEY,
            pub_name TEXT UNIQUE NOT NULL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Magazines (
            mag_id INTEGER PRIMARY KEY,
            mag_name TEXT UNIQUE NOT NULL,
            pub_id INTEGER,
            FOREIGN KEY (pub_id) REFERENCES Publishers(pub_id)
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            sub_id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            mag_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
            FOREIGN KEY (mag_id) REFERENCES magazines (mag_id)
        )
        """)
        print("Tables created successfully.")


    #-------------- Task 3: Populate Tables with Data ---------------

    # Populating the DB with data
    
        add_publisher(cursor, "Northwind Media")
        add_publisher(cursor, "Blue Harbor Press")
        add_publisher(cursor, "Summit Publishing")

        add_magazine(cursor, "Cloud Monthly", "Northwind Media")
        add_magazine(cursor, "Home Cooking Today", "Blue Harbor Press")
        add_magazine(cursor, "Trail and Peak", "Summit Publishing")
        add_magazine(cursor, "Azure Weekly", "Northwind Media")

        add_subscriber(cursor, "Maria Lopez", "12 Oak St, Cleveland, OH")
        add_subscriber(cursor, "James Carter", "48 Pine Ave, Boston, MA")
        add_subscriber(cursor, "Maria Lopez", "900 Lake Rd, Austin, TX")
        add_subscriber(cursor, "Vijju kinjara", "98 quail ridge dr, NJ")

        add_subscription(cursor, "Maria Lopez", "12 Oak St, Cleveland, OH", "Cloud Monthly", "2027-06-30")
        add_subscription(cursor, "Maria Lopez", "12 Oak St, Cleveland, OH", "Trail and Peak", "2027-03-31")
        add_subscription(cursor, "James Carter", "48 Pine Ave, Boston, MA", "Cloud Monthly", "2027-12-31")

        conn.commit()


        # ----- TASK 4: Write SQL Queries ----------

   # 1. Write a query to retrieve all information from the subscribers table.

    print("1. Print all subscribers: \n")
    cursor.execute("SELECT * FROM subscribers")
    for row in cursor.fetchall():
        print(row)

    # 2. Write a query to retrieve all magazines sorted by name
    print("2. MAgazines sorted by name: \n")
    cursor.execute("SELECT * FROM Magazines ORDER BY mag_name")
    for row in cursor.fetchall():
        print(row)

    # 3. Write a query to find magazines for a particular publisher,
    #  one of the publishers you created. This requires a JOIN.
    print("3. Find magazines for particular publisher \n")
    cursor.execute("""
            SELECT m.mag_id, m.mag_name, p.pub_name
            FROM magazines AS m
            JOIN publishers AS p ON m.pub_id = p.pub_id
            WHERE p.pub_name = "Northwind Media"
            """
        )
    for row in cursor.fetchall():
        print(row)



    conn.close()

except sqlite3.Error as e:
    print(f"A database error occurred: {e}")
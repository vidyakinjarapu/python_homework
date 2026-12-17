# Task 5: Read Data into a DataFrame

import pandas as pd
import sqlite3

try:
    with sqlite3.connect("../db/lesson.db") as conn:
        sql_statement = """
            SELECT line_items.line_item_id,
                    line_items.quantity,
                    line_items.product_id,
                    products.product_name,
                    products.price
            FROM line_items
            JOIN products ON line_items.product_id = products.product_id
        """

        df = pd.read_sql(sql_statement, conn)
        print(df.head(5))

        # add total column to dataframe
        df["total"] = df["quantity"] * df["price"]
        print(df.head(5))

        # group by products
        summary = df.groupby("product_id").agg({
            "line_item_id" : "count",
            "total" : "sum",
            "product_name" : "first"
        })
        print("\nSummary by product:")
        print(summary.head())

        # sorting df
        summary = summary.sort_values("product_name")

        # write to csv
        summary.to_csv("order_summary.csv")
        print("summary has been added to csv file")

    conn.close()

except (sqlite3.Error, pd.errors.DatabaseError) as e:
    print(f"A database error occurred: {e}")


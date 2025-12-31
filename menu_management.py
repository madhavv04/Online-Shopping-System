from config import con, cur


# ---------------- VIEW MENU ----------------
def view_menu(show_all=True):
    if show_all:
        query = "SELECT product_id, Product_Name, Category, Price, Available FROM product"
        cur.execute(query)
    else:
        query = "SELECT product_id, Product_Name, Category, Price, Available FROM product WHERE Available='Y'"
        cur.execute(query)

    products = cur.fetchall()

    if not products:
        print("Menu is empty.")
        return

    print("\nFood Menu:")
    print("{:<6} {:<20} {:<15} {:<8} {:<10}".format(
        "ID", "Name", "Category", "Price", "Available"
    ))

    for p in products:
        print("{:<6} {:<20} {:<15} {:<8} {:<10}".format(
            p[0], p[1], p[2], p[3], p[4]
        ))


# ---------------- ADD ITEM ----------------
def add_item():
    name = input("Name: ").strip()
    category = input("Category: ").strip()

    try:
        price = float(input("Price: ").strip())
    except ValueError:
        print("Invalid price.")
        return

    available = input("Is Available? (Y/N): ").strip().upper()
    if available not in ('Y', 'N'):
        print("Invalid availability.")
        return

    query = """
        INSERT INTO product (Product_Name, Category, Price, Available) VALUES (%s, %s, %s, %s)
        """
    cur.execute(query, (name, category, price, available))
    con.commit()

    print("Product added successfully.")


# ---------------- UPDATE ITEM ----------------
def update_item():
    try:
        product_id = int(input("Enter Product ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return

    cur.execute("SELECT Product_Name, Category, Price, Available FROM product WHERE product_id=%s",(product_id))
    product = cur.fetchone()

    if not product:
        print("Product not found.")
        return

    print("Press Enter to keep old value.")

    new_name = input(f"Name [{product[0]}]: ").strip()
    new_category = input(f"Category [{product[1]}]: ").strip()
    new_price = input(f"Price [{product[2]}]: ").strip()
    new_available = input(f"Available (Y/N) [{product[3]}]: ").strip().upper()

    name = new_name if new_name else product[0]
    category = new_category if new_category else product[1]
    price = float(new_price) if new_price else product[2]
    available = new_available if new_available in ('Y', 'N') else product[3]

    query = """
        UPDATE product
        SET Product_Name=%s, Category=%s, Price=%s, Available=%s
        WHERE product_id=%s
    """
    cur.execute(query, (name, category, price, available, product_id))
    con.commit()

    print("Product updated successfully.")


def delete_item():
    try:
        product_id = int(input("Enter Product ID to delete permanently: "))
    except ValueError:
        print("Invalid ID.")
        return

    # Check product exists
    cur.execute(
        "SELECT Product_Name FROM product WHERE product_id=%s",
        (product_id,)
    )
    product = cur.fetchone()

    if not product:
        print("Product not found.")
        return

    confirm = input(
        f"⚠ WARNING: This will permanently delete '{product[0]}' "
        f"AND all related order records. Continue? (Y/N): "
    ).strip().upper()

    if confirm != 'Y':
        print("Delete cancelled.")
        return

    try:
        # 1 Delete from order_items
        cur.execute(
            "DELETE FROM order_items WHERE product_id=%s",
            (product_id,)
        )

        # 2️ Delete orphan orders (optional but clean)
        cur.execute("""
            DELETE FROM orders
            WHERE order_id NOT IN (SELECT DISTINCT order_id FROM order_items)
        """)

        # 3 Delete product
        cur.execute(
            "DELETE FROM product WHERE product_id=%s",
            (product_id,)
        )

        con.commit()
        print("Product and related order records deleted permanently.")

    except Exception as e:
        con.rollback()
        print("Delete failed:", e)




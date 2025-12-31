# from cart import Cart
# from storage import read_menu, read_orders
# from orders import place_order

# def show_customer_menu():
#     print("-" * 30)
#     print("Customer Menu")
#     print("1. View Food Menu")
#     print("2. Add Item to Cart")
#     print("3. View Cart")
#     print("4. Update / Remove Cart Item")
#     print("5. Place Order")
#     print("6. View My Orders")
#     print("7. Logout")
#     print("-" * 30)

# def customer_menu(user):
#     cart = Cart()

#     while True:
#         show_customer_menu()
#         ch = input("Choose (1-7): ").strip()

#         # 1️ View Food Menu
#         if ch == '1':
#             menu = read_menu()
#             if not menu:
#                 print("Menu is empty.")
#                 continue

#             print("\nAvailable Food Items:")
#             print("{:<5} {:<20} {:<10} {:<8}".format("ID", "Name", "Category", "Price"))
#             for item in menu:
#                 if item.get("is_available", True):
#                     print("{:<5} {:<20} {:<10} {:<8}".format(
#                         item["item_id"], item["name"], item["category"], item["price"]
#                     ))

#         # 2️ Add to Cart
#         elif ch == '2':
#             try:
#                 item_id = int(input("Enter Item ID: "))
#                 qty = int(input("Enter Quantity: "))
#             except ValueError:
#                 print("Invalid input.")
#                 continue

#             menu = read_menu()
#             item = next((m for m in menu if m["item_id"] == item_id and m.get("is_available", True)), None)

#             if not item:
#                 print("Item not available.")
#             else:
#                 cart.add(item["item_id"], item["name"], item["price"], qty)
#                 print("Item added to cart.")

#         # 3️ View Cart
#         elif ch == '3':
#             if cart.is_empty():
#                 print("Cart is empty.")
#                 continue

#             print("\nYour Cart:")
#             print("{:<5} {:<20} {:<5} {:<8} {:<10}".format("ID", "Name", "Qty", "Price", "Total"))
#             for it in cart.items:
#                 print("{:<5} {:<20} {:<5} {:<8} {:<10}".format(
#                     it["item_id"], it["name"], it["qty"], it["price"], it["price"] * it["qty"]
#                 ))
#             print("Subtotal:", cart.subtotal())

#         # 4️ Update / Remove Cart
#         elif ch == '4':
#             if cart.is_empty():
#                 print("Cart is empty.")
#                 continue

#             try:
#                 item_id = int(input("Enter Item ID to update/remove: "))
#                 new_qty = int(input("Enter new quantity (0 to remove): "))
#             except ValueError:
#                 print("Invalid input.")
#                 continue

#             cart.update_qty(item_id, new_qty)
#             print("Cart updated.")

#         # 5️ Place Order
#         elif ch == '5':
#             if cart.is_empty():
#                 print("Cart is empty.")
#                 continue

#             use_addr = input("Use saved address? (Y/N): ").lower()
#             if use_addr == 'y':
#                 addr = user["Address"]
#             else:
#                 addr = input("Enter delivery address: ")

#             place_order(user, cart, delivery_address=addr)

#         # 6️ View My Orders
#         elif ch == '6':
#             orders = read_orders()
#             my_orders = [o for o in orders if o["user_id"] == user["Id"]]

#             if not my_orders:
#                 print("No orders found.")
#                 continue

#             for o in my_orders:
#                 print(f"Order {o['order_id']} | Amount: {o['total_amount']} | Status: {o['status']}")

#         # 7️ Logout
#         elif ch == '7':
#             print("Logging out...")
#             break

#         else:
#             print("Invalid option.")


from cart import Cart
from orders import place_order
from config import con, cur


def show_customer_menu():
    print("\n" + "-" * 30)
    print("Customer Menu")
    print("-" * 30)
    print("1. View Food Menu")
    print("2. Add Item to Cart")
    print("3. View Cart")
    print("4. Update / Remove Cart Item")
    print("5. Place Order")
    print("6. View My Orders")
    print("7. Logout")
    print("-" * 30)


def customer_menu(user):
    """
    user -> tuple returned from login
    user[0] = user_id
    user[5] = address
    """
    cart = Cart()

    while True:
        show_customer_menu()
        choice = input("Choose option (1-7): ").strip()

        # 1 VIEW FOOD MENU (FROM DATABASE)
        if choice == '1':
            query = """
                SELECT product_id, Product_Name, Category, Price
                FROM product
                WHERE Available = 'Y'
            """
            cur.execute(query)
            products = cur.fetchall()

            if not products:
                print("No food items available.")
                continue

            print("\nAvailable Food Items:")
            print("{:<5} {:<20} {:<15} {:<8}".format(
                "ID", "Name", "Category", "Price"
            ))
            for p in products:
                print("{:<5} {:<20} {:<15} {:<8}".format(
                    p[0], p[1], p[2], p[3]
                ))

        # 2 ADD ITEM TO CART
        elif choice == '2':
            try:
                item_id = int(input("Enter Product ID: "))
                qty = int(input("Enter Quantity: "))
            except ValueError:
                print("Invalid input.")
                continue

            query = """
                SELECT product_id, Product_Name, Price
                FROM product
                WHERE product_id = %s AND Available = 'Y'
            """
            cur.execute(query, (item_id,))
            product = cur.fetchone()

            if not product:
                print("Product not available.")
                continue

            cart.add(product[0], product[1], product[2], qty)
            print("Item added to cart successfully.")

        # 3 VIEW CART
        elif choice == '3':
            if cart.is_empty():
                print("Cart is empty.")
                continue

            print("\nYour Cart:")
            print("{:<5} {:<20} {:<5} {:<8} {:<10}".format(
                "ID", "Name", "Qty", "Price", "Total"
            ))
            for item in cart.items:
                print("{:<5} {:<20} {:<5} {:<8} {:<10}".format(
                    item["item_id"],
                    item["name"],
                    item["qty"],
                    item["price"],
                    item["price"] * item["qty"]
                ))

            print(f"Subtotal: {cart.subtotal()}")

        # 4 UPDATE / REMOVE CART ITEM
        elif choice == '4':
            if cart.is_empty():
                print("Cart is empty.")
                continue

            try:
                item_id = int(input("Enter Product ID to update/remove: "))
                new_qty = int(input("Enter new quantity (0 to remove): "))
            except ValueError:
                print("Invalid input.")
                continue

            cart.update_qty(item_id, new_qty)
            print("Cart updated.")

        # 5 PLACE ORDER (DATABASE)
        elif choice == '5':
            if cart.is_empty():
                print("Cart is empty. Cannot place order.")
                continue

            use_addr = input("Use saved address? (Y/N): ").lower()
            if use_addr == 'y':
                delivery_address = user[5]   # address from user table
            else:
                delivery_address = input("Enter delivery address: ")

            place_order(user, cart, delivery_address)

        # 6 VIEW MY ORDERS 
        elif choice == '6':
            query = """
                SELECT order_id, total_amount, status, order_time
                FROM orders
                WHERE user_id = %s
                ORDER BY order_time DESC
            """
            cur.execute(query, (user[0],))
            orders = cur.fetchall()

            if not orders:
                print("No orders found.")
                continue

            print("\nMy Orders:")
            print("{:<8} {:<12} {:<10} {:<20}".format(
                "OrderID", "Amount", "Status", "Order Time"
            ))
            for o in orders:
                print("{:<8} {:<12} {:<10} {:<20}".format(
                    o[0], o[1], o[2], str(o[3])
                ))

        # 7 LOGOUT
        elif choice == '7':
            print("Logging out...")
            break

        else:
            print("Invalid option. Please select 1-7.")

from menu_management import view_menu, add_item, update_item, delete_item
from config import con, cur


class Admin:

    def Admin_actions(self):

        while True:
            print("\n" + "-" * 30)
            print("Admin Menu")
            print("-" * 30)
            print("1. View Food Menu")
            print("2. Add Food Item")
            print("3. Update Food Item")
            print("4. Delete Food Item")
            print("5. View All Orders")
            print("6. View Sales Summary / Reports")
            print("7. Logout")
            print("-" * 30)

            action = input("Select the action you want to perform: ").strip()

            # 1 View Food Menu
            if action == '1':
                view_menu(show_all=True)

            # 2 Add Food Item
            elif action == '2':
                add_item()

            # 3 Update Food Item
            elif action == '3':
                update_item()

            # 4 Delete Food Item
            elif action == '4':
                delete_item()

            # 5 View All Orders 
            elif action == '5':
                query = """
                    SELECT o.order_id, u.Full_Name, o.total_amount, o.status, o.order_time
                    FROM orders o
                    JOIN user u ON o.user_id = u.user_id
                    ORDER BY o.order_time DESC
                """
                cur.execute(query)
                orders = cur.fetchall()

                if not orders:
                    print("No orders yet.")
                else:
                    print("\nAll Orders:")
                    print("{:<8} {:<20} {:<12} {:<12} {:<20}".format(
                        "OrderID", "Customer", "Amount", "Status", "Order Time"
                    ))
                    for o in orders:
                        print("{:<8} {:<20} {:<12} {:<12} {:<20}".format(
                            o[0], o[1], o[2], o[3], str(o[4])
                        ))

            # 6️ Sales Summary / Reports 
            elif action == '6':
                cur.execute("SELECT COUNT(*), SUM(total_amount) FROM orders")
                result = cur.fetchone()

                total_orders = result[0] if result[0] else 0
                total_revenue = result[1] if result[1] else 0

                print("\nSales Summary:")
                print(f"Total Orders  : {total_orders}")
                print(f"Total Revenue : {total_revenue}")

            # 7 Logout
            elif action == '7':
                print("Logging out...")
                break

            else:
                print("Invalid Input! Select 1-7.")

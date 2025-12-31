# from storage import add_orders, next_order_id
# from datetime import datetime

# TAX_PERCENT = 5.0
# DELIVERY_CHARGE = 40.0

# def compute_bill(cart):
#     subtotal = cart.subtotal()
#     tax = round((TAX_PERCENT/100.0) * subtotal, 2)
#     total = round(subtotal + tax + DELIVERY_CHARGE, 2)
#     return {
#         "subtotal": subtotal,
#         "tax": tax,
#         "delivery_charge": DELIVERY_CHARGE,
#         "total_amount": total
#     }

# def place_order(user, cart, delivery_address=None, payment_method="COD"):
#     if cart.is_empty():
#         print("Cart is empty. Cannot place order.")
#         return None
#     order_items = []
#     for it in cart.items:
#         order_items.append({
#             "item_id": it["item_id"],
#             "name": it["name"],
#             "price": it["price"],
#             "qty": it["qty"],
#             "line_total": it["price"] * it["qty"]
#         })
#     bill = compute_bill(cart)
#     order_id = next_order_id()
#     order = {
#         "order_id": order_id,
#         "user_id": user["Id"],
#         "customer_name": user["Name"],
#         "delivery_address": delivery_address or user.get("Address"),
#         "items": order_items,
#         "subtotal": bill["subtotal"],
#         "tax": bill["tax"],
#         "delivery_charge": bill["delivery_charge"],
#         "total_amount": bill["total_amount"],
#         "payment_method": payment_method,
#         "status": "Placed",
#         "order_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     }
#     add_orders(order)
#     cart.clear()
#     print(f"Order placed successfully! Your order id is: {order_id}")
#     return order


from datetime import datetime
from config import con, cur

TAX_PERCENT = 5
DELIVERY_CHARGE = 40

def place_order(user, cart, delivery_address):
    if cart.is_empty():
        print("Cart is empty.")
        return

    subtotal = cart.subtotal()
    tax = (subtotal * TAX_PERCENT) / 100
    total = subtotal + tax + DELIVERY_CHARGE

    # Customer will insert into orders table
    query = """
        insert into orders
        (user_id, delivery_address, subtotal, tax, delivery_charge, total_amount, status, order_time)
        values (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cur.execute(query, (
        user[0],          # user_id
        delivery_address,
        subtotal,
        tax,
        DELIVERY_CHARGE,
        total,
        "Placed",
        datetime.now()
    ))
    con.commit()

    order_id = cur.lastrowid   # auto-generated order_id

    # Insert into order_items table
    item_query = """
        insert into order_items
        (order_id, product_id, price, quantity, line_total)
        values (%s,%s,%s,%s,%s)
    """

    for item in cart.items:
        cur.execute(item_query, (
            order_id,
            item["item_id"],
            item["price"],
            item["qty"],
            item["price"] * item["qty"]
        ))

    con.commit()
    cart.clear()

    print(f"Order placed successfully! Order ID: {order_id}")

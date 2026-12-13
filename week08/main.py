from pathlib import Path
from cafe import Order
from storage import load_menu, save_menu, append_order, load_orders, write_report


def main():
    try:
        menu = load_menu()
    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return

    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        try:
            command = input("\nmenu / order / history / report / quit: ").strip().lower()
        except EOFError:
            break

        if command == "menu":
            for item in menu.values():
                print(item)

        elif command == "order":
            customer = input("Customer name: ").strip()
            if not customer:
                print("Customer name cannot be empty.")
                continue

            order_id = len(load_orders()) + 1
            order = Order(order_id, customer)

            while True:
                code = input("Item code (or done): ").strip().upper()
                if code == "DONE":
                    break

                if code not in menu:
                    print("Unknown code.")
                    continue

                item = menu[code]
                qty_str = input("Quantity: ").strip()
                try:
                    qty = int(qty_str)
                except ValueError:
                    print("Enter a whole number.")
                    continue

                if qty < 1:
                    print("Quantity must be at least 1.")
                    continue

                if not order.add(item, qty):
                    print(f"Not enough stock. Available: {item.stock}")
                else:
                    print(f"Added: {qty} x {item.name}")

            if not order.lines:
                print("Order cancelled (no items).")
            else:
                print(order.receipt())
                append_order(order)
                save_menu(menu)

        elif command == "history":
            orders = load_orders()
            if not orders:
                print("No orders yet.")
            else:
                for order_id, customer, items, total in orders:
                    total_items = sum(items.values())
                    print(f"{order_id} | {customer} | {total_items} items | {total:.2f} TRY")

        elif command == "report":
            orders = load_orders()
            total_orders = len(orders)
            total_revenue = sum(o[3] for o in orders)
            avg_order = total_revenue / total_orders if total_orders > 0 else 0.0

            item_totals = {}
            category_totals = {cat: 0 for cat in ["coffee", "tea", "food"]}

            for _, _, items, _ in orders:
                for code, qty in items.items():
                    item_totals[code] = item_totals.get(code, 0) + qty
                    if code in menu:
                        cat = menu[code].category
                        category_totals[cat] = category_totals.get(cat, 0) + qty

            best_seller_name = "None"
            best_seller_qty = 0
            for code, qty in item_totals.items():
                if qty > best_seller_qty:
                    best_seller_qty = qty
                    best_seller_name = menu[code].name if code in menu else code

            low_stock = [
                f"{item.name} ({item.stock})"
                for item in menu.values()
                if item.stock < 5
            ]
            low_stock_str = ", ".join(low_stock) if low_stock else "None"

            report_lines = [
                f"Orders: {total_orders}",
                f"Revenue: {total_revenue:.2f} TRY",
                f"Average order: {avg_order:.2f} TRY",
                f"Best seller: {best_seller_name} ({best_seller_qty})",
                "Items sold by category:",
                f"  coffee: {category_totals.get('coffee', 0)}",
                f"  tea: {category_totals.get('tea', 0)}",
                f"  food: {category_totals.get('food', 0)}",
                f"Low stock: {low_stock_str}",
            ]

            for line in report_lines:
                print(line)

            write_report(report_lines)
            print("Report saved to data/report.txt")

        elif command == "quit":
            print("Goodbye.")
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()

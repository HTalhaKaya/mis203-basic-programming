from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"

def load_menu():
    menu = {}
    menu_file = DATA / "menu.txt"
    if not menu_file.exists():
        raise FileNotFoundError("menu.txt not found")
    
    with open(menu_file, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line_str = line.strip()
            if not line_str:
                continue
            parts = line_str.split("|")
            if len(parts) != 5:
                print(f"Skipped line {i}: {line_str}")
                continue
            code, name, category, price_str, stock_str = parts
            if category not in CATEGORIES:
                print(f"Skipped line {i}: {line_str}")
                continue
            try:
                price = float(price_str)
                stock = int(stock_str)
            except ValueError:
                print(f"Skipped line {i}: {line_str}")
                continue
            
            menu[code.upper()] = MenuItem(code, name, category, price, stock)
    return menu

def save_menu(menu):
    DATA.mkdir(exist_ok=True)
    with open(DATA / "menu.txt", "w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")

def append_order(order):
    DATA.mkdir(exist_ok=True)
    with open(DATA / "orders.txt", "a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")

def load_orders():
    orders = []
    orders_file = DATA / "orders.txt"
    if not orders_file.exists():
        return orders
        
    with open(orders_file, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) != 4:
                continue
            order_id = int(parts[0])
            customer = parts[1]
            items_str = parts[2].split(",")
            items = {}
            for item in items_str:
                if ":" in item:
                    code, qty = item.split(":")
                    items[code.upper()] = int(qty)
            total = float(parts[3])
            orders.append((order_id, customer, items, total))
    return orders

def write_report(lines):
    DATA.mkdir(exist_ok=True)
    with open(DATA / "report.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

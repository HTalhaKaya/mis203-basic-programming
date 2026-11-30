products = {
    "P1": {"name": "Book", "price": 100, "stock": 10},
    "P2": {"name": "Pen", "price": 20, "stock": 50},
}

while True:
    cmd = input("\nCommand (show / sell / restock / report / exit): ")

    if cmd == "show":
        for code, info in products.items():
            print(code, info["name"], info["price"], info["stock"])

    elif cmd == "sell":
        code = input("Code: ")
        qty = int(input("Qty: "))
        if code in products and products[code]["stock"] >= qty:
            products[code]["stock"] -= qty
            print("Sold!")
        else:
            print("Error!")

    elif cmd == "restock":
        code = input("Code: ")
        qty = int(input("Qty: "))
        if code in products:
            products[code]["stock"] += qty
            print("Restocked!")
        else:
            print("Error!")

    elif cmd == "report":
        total = 0
        for info in products.values():
            total += info["price"] * info["stock"]
        print("Total value:", total)

    elif cmd == "exit":
        break

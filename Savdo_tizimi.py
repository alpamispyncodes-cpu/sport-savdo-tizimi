
product_names = ["Koptok", "Raketka", "Gantel", "Arqon"]
prices = [15, 35, 18, 6]
delivery_types = ["Oddiy", "Tezkor"]
delivery_prices = [1, 4]
cart = {}
menu = ["Mahsulotlar", "Savatga qo'shish", "Hisob", "To'lov", "Chiqish"]


def show_products():
    print("--- MAHSULOTLAR ---")
    for i in range(len(product_names)):
        print(f"{product_names[i]} - ${prices[i]}")


def add_to_cart():
    name = input("Mahsulot nomi: ")
    if name not in product_names:
        print("Bunday mahsulot yo'q")
        return

    try:
        count = int(input("Nechta olmoqchisiz: "))
    except ValueError:
        print("Faqat son kiriting!")
        return

    if count <= 0:
        print("Son 0 dan katta bo'lsin!")
        return

    if name in cart:
        cart[name] += count
    else:
        cart[name] = count

    print("Savatga qo'shildi!")


def get_total():
    if len(cart) == 0:
        print("Savat bo'sh")
        return 0

    print()
    print("--- HISOB ---")
    total = 0
    for name, count in cart.items():
        index = product_names.index(name)
        item_total = prices[index] * count
        total += item_total
        print(f"{name} x {count} = ${item_total}")

    print(f"Jami: ${total}")
    return total


def choose_delivery():
    """Shows delivery types and prices!"""
    print()
    print("--- YETKAZIB BERISH ---")
    for i in range(len(delivery_types)):
        print(f"{i + 1}. {delivery_types[i]} - ${delivery_prices[i]}")

    choice = input("Turini tanlang: ")
    if choice == "1" or choice.lower() == "oddiy":
        return delivery_prices[0]
    elif choice == "2" or choice.lower() == "tezkor":
        return delivery_prices[1]
    else:
        print("Bunday tur yo'q, Oddiy tanlandi.")
        return delivery_prices[0]


def pay(balance):
    total = get_total()
    if total == 0:
        return balance

    delivery_cost = choose_delivery()
    full_total = total + delivery_cost
    print(f"Yetkazib berish bilan jami: ${full_total}")

    if balance >= full_total:
        balance -= full_total
        cart.clear()
        print("Buyurtma qabul qilindi!")
    else:
        print("Mablag' yetarli emas")

    return balance


def online_shop():
    balance = 150 

    while True:
        print()
        for i in range(len(menu)):
            print(f"{i + 1}. {menu[i]}")

        choice = input("Tanlang (1-5): ")

        if choice == "1":
            show_products()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            get_total()
        elif choice == "4":
            balance = pay(balance)
            print(f"Yangi balans: ${balance}")
        elif choice == "5":
            print("Bye Bye")
            break


online_shop()

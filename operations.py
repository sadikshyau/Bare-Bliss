# operations.py
from datetime import datetime
import write

def sell_products(product_dictionary):
    name = input("Enter customer's name: ")
    phone_number = input("Enter customer's phone number: ")
    purchased_products = []
    total = 0
    shipping_cost = 0
    more_products = True

    while more_products:
        print("\nAvailable Products:")
        print("S.N. | Product Name       | Company Name     | Qty | Price | Country")
        print("-" * 70)
        for pid in product_dictionary:
            data = product_dictionary[pid]
            selling_price = int(data[3]) * 2
            print("%-4d | %-18s | %-16s | %-3s | %-5d | %s" % (pid, data[0], data[1], data[2], selling_price, data[4]))
        print("-" * 70)

        try:
            selected_id = int(input("Enter Product ID to buy: "))
            if selected_id not in product_dictionary:
                print("Invalid Product ID!")
                continue

            product_quantity = int(input("Enter quantity to buy: "))
            stock_quantity = int(product_dictionary[selected_id][2])
            free_items = product_quantity // 3
            total_required = product_quantity + free_items

            while product_quantity <= 0 or total_required > stock_quantity:
                print("Not enough stock. Please re-enter quantity.")
                product_quantity = int(input("Enter quantity to buy: "))
                free_items = product_quantity // 3
                total_required = product_quantity + free_items

            print("You received " + str(free_items) + " free item(s) under our 'Buy 3 Get 1 Free' offer!")

            product_dictionary[selected_id][2] = str(stock_quantity - total_required)
            pname = product_dictionary[selected_id][0]
            unit_price = int(product_dictionary[selected_id][3]) * 2
            total_price = unit_price * product_quantity
            purchased_products.append([pname, product_quantity, free_items, unit_price, total_price])
            total += total_price

            more = input("Do you want to buy more items? (Y/N): ")
            if more.upper() != "Y":
                more_products = False

        except ValueError:
            print("Please enter a valid number.")
            continue

    if input("Do you want shipping? (Y/N): ").upper() == "Y":
        shipping_cost = 500

    grand_total = total + shipping_cost
    today = datetime.now()

    write.write_products(product_dictionary)

    print("\n" + "=" * 60)
    print(" " * 20 + "Aura Skin Official Bill")
    print("=" * 60)
    print("Customer Name: " + name)
    print("Phone Number: " + phone_number)
    print("Date: " + today.strftime('%Y-%m-%d %H:%M:%S'))
    print("-" * 60)
    print("{:<15}{:<5}{:<6}{:<12}{:<10}".format("Product", "Qty", "Free", "Unit Price", "Total"))
    print("-" * 60)
    for i in purchased_products:
        print("{:<15}{:<5}{:<6}{:<12}{:<10}".format(i[0], i[1], i[2], i[3], i[4]))
    print("-" * 60)
    if shipping_cost > 0:
        print("{:<38}{:<10}".format("Shipping", shipping_cost))
    print("{:<38}{:<10}".format("Grand Total", grand_total))
    print("=" * 60)
    print("Thank you for shopping with us!\n")

    filename = name.replace(" ", "_") + phone_number + ".txt"
    write.save_bill(filename, name, phone_number, purchased_products, shipping_cost, grand_total, today)


def restock_products(product_dictionary):
    print("\n\t\t\t\t\tRestocking Products From Manufacturer\n")

    more_restocking = True
    total_cost = 0
    restocked_items = []
    today = datetime.now()

    while more_restocking:
        print("S.N. | Product Name       | Company Name     | Qty | Price | Country")
        print("-" * 70)
        for pid in product_dictionary:
            data = product_dictionary[pid]
            print("%-4d | %-18s | %-16s | %-3s | %-5s | %s" % (pid, data[0], data[1], data[2], data[3], data[4]))
        print("-" * 70)

        try:
            selected_id = int(input("Enter Product ID to restock: "))
            if selected_id not in product_dictionary:
                print("Invalid Product ID!")
                continue

            additional_qty = int(input("Enter quantity to add for '" + product_dictionary[selected_id][0] + "': "))
            if additional_qty > 0:
                current_qty = int(product_dictionary[selected_id][2])
                new_qty = current_qty + additional_qty
                product_dictionary[selected_id][2] = str(new_qty)

                unit_price = int(product_dictionary[selected_id][3])
                cost = unit_price * additional_qty
                restocked_items.append([product_dictionary[selected_id][0], additional_qty, unit_price, cost])
                total_cost += cost

            more = input("Do you want to restock more items? (Y/N): ")
            if more.upper() != "Y":
                more_restocking = False

        except ValueError:
            print("Invalid quantity entered. Please try again.")
            continue

    write.write_products(product_dictionary)

    print("\n" + "=" * 60)
    print(" " * 18 + "Aura Skin Restocking Invoice")
    print("=" * 60)
    print("Date: " + today.strftime('%Y-%m-%d %H:%M:%S'))
    print("-" * 60)
    print("{:<15}{:<5}{:<12}{:<10}".format("Product", "Qty", "Unit Price", "Total"))
    print("-" * 60)
    for item in restocked_items:
        print("{:<15}{:<5}{:<12}{:<10}".format(item[0], item[1], item[2], item[3]))
    print("-" * 60)
    print("{:<32}{:<10}".format("Grand Total", total_cost))
    print("=" * 60)
    print("Thank you for restocking your store!\n")

    restock_filename = "RestockInvoice_" + today.strftime("%Y%m%d_%H%M%S") + ".txt"
    write.save_restock_invoice(restock_filename, restocked_items, total_cost, today)
    print("Restocking invoice saved as '" + restock_filename + "'\n")

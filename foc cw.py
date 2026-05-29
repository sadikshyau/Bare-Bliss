from datetime import datetime


# Read product data
file = open("product.txt", "r")
product_dictionary = {}
original_stock = {}
product_id = 1
for line in file:
    line = line.replace("\n", "")
    parts= line.split(",")
    product_dictionary.update({product_id: line.split(",")})
    original_stock[product_id] = parts[2]
    product_id += 1
file.close()


again = True
while again == True:
    print("\n" + "-" * 100)
    print("\t\t\t\t\t\t\t\tAura Skin ")
    print("\t\t\t\t\t\t Balaju, Kathmandu | Phone No: 9803166206")
    print("\t\t\t\t\t\t\tWelcome To The System!!\n\t\t\t\t\t\tHope You Are Having A Great Day!!")
    print("-" * 100)
    print("1. Sale product to customer")
    print("2. Purchase from Manufacturer")
    print("3. Exit from the system")
    print("-" * 100)

    product_options = input("Enter the option to continue: ")

    if product_options == "1":
        print("\nThank you for selling the product!")
        name = input("Enter customer's name: ")
        phone_number = input("Enter customer's phone number: ")
        purchased_products = []
        total = 0
        grand_total = 0
        shipping_cost = 0
        more_products = True

        while more_products:
            print("\nAvailable Products:")
            print("S.N. | Product Name       | Company Name     | Qty | Price | Country")
            print("-" * 70)
            for pid, data in product_dictionary.items():
                selling_price = int(data[3]) * 2
                print(f"{pid:<4} | {data[0]:<18} | {data[1]:<16} | {data[2]:<3} | {selling_price:<5} | {data[4]}")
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

                print(f"You received {free_items} free item(s) under our 'Buy 3 Get 1 Free' offer!")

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

        # Save updated stock
        file = open("product.txt", "w")
        for data in product_dictionary.values():
            file.write(",".join(data) + "\n")
        file.close()

        # Print Bill to console
        print("\n" + "=" * 60)
        print(" " * 20 + "Aura Skin Official Bill")
        print("=" * 60)
        print(f"Customer Name: {name}")
        print(f"Phone Number: {phone_number}")
        print(f"Date: {today.strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 60)
        print(f"{'Product':<15}{'Qty':<5}{'Free':<6}{'Unit Price':<12}{'Total':<10}")
        print("-" * 60)
        for i in purchased_products:
            print(f"{i[0]:<15}{i[1]:<5}{i[2]:<6}{i[3]:<12}{i[4]:<10}")
        print("-" * 60)
        if shipping_cost > 0:
            print(f"{'Shipping':<38}{shipping_cost:<10}")
        print(f"{'Grand Total':<38}{grand_total:<10}")
        print("=" * 60)
        print("Thank you for shopping with us!\n")

        # Save Bill to file
        filename = name.replace(" ", "_") + str(phone_number) + ".txt"
        with open(filename, "w") as bill:
            bill.write("=" * 60 + "\n")
            bill.write(" " * 20 + "Aura Skin Official Bill\n")
            bill.write("=" * 60 + "\n")
            bill.write(f"Customer Name: {name}\n")
            bill.write(f"Phone Number: {phone_number}\n")
            bill.write(f"Date: {today.strftime('%Y-%m-%d %H:%M:%S')}\n")
            bill.write("-" * 60 + "\n")
            bill.write(f"{'Product':<15}{'Qty':<5}{'Free':<6}{'Unit Price':<12}{'Total':<10}\n")
            bill.write("-" * 60 + "\n")
            for i in purchased_products:
                bill.write(f"{i[0]:<15}{i[1]:<5}{i[2]:<6}{i[3]:<12}{i[4]:<10}\n")
            bill.write("-" * 60 + "\n")
            if shipping_cost > 0:
                bill.write(f"{'Shipping':<38}{shipping_cost:<10}\n")
            bill.write(f"{'Grand Total':<38}{grand_total:<10}\n")
            bill.write("=" * 60 + "\n")
            bill.write("Thank you for shopping with us!\n")


    elif product_options == "2":
        print("\n\t\t\t\t\t\t\tRestocking Products From Manufacturer\n")

        more_restocking = True
        total_cost = 0
        restocked_items = []
        today = datetime.now()

        while more_restocking:
            print("S.N. | Product Name       | Company Name     | Qty | Price | Country")
            print("-" * 70)
            for pid, data in product_dictionary.items():
                print("{:<4} | {:<18} | {:<16} | {:<3} | {:<5} | {}".format(pid, data[0], data[1], data[2], data[3], data[4]))
            print("-" * 70)

            try:
                selected_id = int(input("Enter Product ID to restock: "))
                if selected_id not in product_dictionary:
                    print("Invalid Product ID!")
                    continue

                additional_qty = int(input("Enter quantity to add for '{}': ".format(product_dictionary[selected_id][0])))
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

        # Save updated stock
        with open("product.txt", "w") as file:
            for data in product_dictionary.values():
                file.write(",".join(data) + "\n")

        # Display restocking invoice
        print("\n" + "=" * 60)
        print(" " * 18 + "Aura Skin Restocking Invoice")
        print("=" * 60)
        print("Date: {}".format(today.strftime('%Y-%m-%d %H:%M:%S')))
        print("-" * 60)
        print("{:<15}{:<5}{:<12}{:<10}".format("Product", "Qty", "Unit Price", "Total"))
        print("-" * 60)
        for item in restocked_items:
            print("{:<15}{:<5}{:<12}{:<10}".format(item[0], item[1], item[2], item[3]))
        print("-" * 60)
        print("{:<32}{:<10}".format("Grand Total", total_cost))
        print("=" * 60)
        print("Thank you for restocking your store!\n")

        # Save invoice to file
        restock_filename = "RestockInvoice_" + today.strftime("%Y%m%d_%H%M%S") + ".txt"
        with open(restock_filename, "w") as invoice:
            invoice.write("=" * 60 + "\n")
            invoice.write(" " * 18 + "Aura Skin Restocking Invoice\n")
            invoice.write("=" * 60 + "\n")
            invoice.write("Date: {}\n".format(today.strftime('%Y-%m-%d %H:%M:%S')))
            invoice.write("-" * 60 + "\n")
            invoice.write("{:<15}{:<5}{:<12}{:<10}\n".format("Product", "Qty", "Unit Price", "Total"))
            invoice.write("-" * 60 + "\n")
            for item in restocked_items:
                invoice.write("{:<15}{:<5}{:<12}{:<10}\n".format(item[0], item[1], item[2], item[3]))
            invoice.write("-" * 60 + "\n")
            invoice.write("{:<32}{:<10}\n".format("Grand Total", total_cost))
            invoice.write("=" * 60 + "\n")
            invoice.write("Thank you for restocking your store!\n")

        print("Restocking invoice saved as '{}'\n".format(restock_filename))

        

    elif product_options == "3":
        again = False
        print("\n\t\t\t\t\t\t\t\tThank you for using the system, have a great day Admin!\n")

    else:
        print(f"\nOption {product_options} not recognized. Please try again.\n")   

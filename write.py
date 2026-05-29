# write.py
def write_products(product_dictionary):
    file = open("product.txt", "w")
    for data in product_dictionary.values():
        file.write(",".join(data) + "\n")
    file.close()

def save_bill(filename, name, phone_number, purchased_products, shipping_cost, grand_total, today):
    bill = open(filename, "w")
    bill.write("=" * 60 + "\n")
    bill.write(" " * 20 + "Aura Skin Official Bill\n")
    bill.write("=" * 60 + "\n")
    bill.write("Customer Name: " + name + "\n")
    bill.write("Phone Number: " + phone_number + "\n")
    bill.write("Date: " + today.strftime('%Y-%m-%d %H:%M:%S') + "\n")
    bill.write("-" * 60 + "\n")
    bill.write("{:<15}{:<5}{:<6}{:<12}{:<10}\n".format("Product", "Qty", "Free", "Unit Price", "Total"))
    bill.write("-" * 60 + "\n")
    for item in purchased_products:
        bill.write("{:<15}{:<5}{:<6}{:<12}{:<10}\n".format(item[0], item[1], item[2], item[3], item[4]))
    bill.write("-" * 60 + "\n")
    if shipping_cost > 0:
        bill.write("{:<38}{:<10}\n".format("Shipping", shipping_cost))
    bill.write("{:<38}{:<10}\n".format("Grand Total", grand_total))
    bill.write("=" * 60 + "\n")
    bill.write("Thank you for shopping with us!\n")
    bill.close()

def save_restock_invoice(filename, restocked_items, total_cost, today):
    invoice = open(filename, "w")
    invoice.write("=" * 60 + "\n")
    invoice.write(" " * 18 + "Aura Skin Restocking Invoice\n")
    invoice.write("=" * 60 + "\n")
    invoice.write("Date: " + today.strftime('%Y-%m-%d %H:%M:%S') + "\n")
    invoice.write("-" * 60 + "\n")
    invoice.write("{:<15}{:<5}{:<12}{:<10}\n".format("Product", "Qty", "Unit Price", "Total"))
    invoice.write("-" * 60 + "\n")
    for item in restocked_items:
        invoice.write("{:<15}{:<5}{:<12}{:<10}\n".format(item[0], item[1], item[2], item[3]))
    invoice.write("-" * 60 + "\n")
    invoice.write("{:<32}{:<10}\n".format("Grand Total", total_cost))
    invoice.write("=" * 60 + "\n")
    invoice.write("Thank you for restocking your store!\n")
    invoice.close()

# read.py
def read_products():
    product_dictionary = {}
    original_stock = {}
    try:
        file = open("product.txt", "r")
        product_id = 1
        for line in file:
            line = line.replace("\n", "")
            parts = line.split(",")
            product_dictionary[product_id] = parts
            original_stock[product_id] = parts[2]
            product_id += 1
        file.close()
    except FileNotFoundError:
        print("product.txt file not found!")
    return product_dictionary, original_stock


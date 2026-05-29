# main.py
import read
import operations

def main():
    product_dictionary, original_stock = read.read_products()

    again = True
    while again:
        print("\n" + "-" * 100)
        print("\t\t\t\t\t\t\tAura Skin")
        print("\t\t\t\t\tBalaju, Kathmandu | Phone No: 9803166206")
        print("\t\t\t\t\tWelcome To The System!!\n\t\t\t\tHope You Are Having A Great Day!!")
        print("-" * 100)
        print("1. Sale product to customer")
        print("2. Purchase from Manufacturer")
        print("3. Exit from the system")
        print("-" * 100)

        choice = input("Enter the option to continue: ")

        if choice == "1":
            operations.sell_products(product_dictionary)
        elif choice == "2":
            operations.restock_products(product_dictionary)
        elif choice == "3":
            print("\nThank you for using the system, have a great day Admin!\n")
            again = False
        else:
            print("\nOption " + choice + " not recognized. Please try again.\n")

if __name__ == "__main__":
    main()

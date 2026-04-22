import requests

BASE_URL = "http://127.0.0.1:5000/items"

def menu():
    while True:
        print("\n1. View items")
        print("2. Add item")
        print("3. Fetch product")
        print("4. Fetch & Save product")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            print(requests.get(BASE_URL).json())

        elif choice == "2":
            name = input("Name: ")
            qty = int(input("Quantity: "))
            print(requests.post(BASE_URL, json={"name": name, "quantity": qty}).json())

        elif choice == "3":
            barcode = input("Barcode: ")
            print(requests.get(f"{BASE_URL}/fetch/{barcode}").json())

        elif choice == "4":
            barcode = input("Barcode: ")
            print(requests.post(f"{BASE_URL}/fetch/{barcode}/save").json())

        elif choice == "5":
            break

if __name__ == "__main__":
    menu()
def display_menu():
    print("\n--- GLOBAL RENTAL SYSTEM ---")
    print("1. Car | 2. Bike | 3. Truck | 4. Van | 5. EV | 6. Search | 7. Exit")
    return input("Selection: ").strip()

def get_rental_input():
    # Brand validation
    brand = ""
    while len(brand) < 2:
        brand = input("Enter Brand: ").strip()
    
    # Rate validation (float)
    while True:
        try:
            rate = float(input("Daily Rate: "))
            if rate > 0: break
        except ValueError: print("Enter a number.")

    # License validation (alphanumeric)
    lic = ""
    while not lic.isalnum():
        lic = input("License (Letters/Numbers): ").strip()

    # Name validation (letters only)
    cust = ""
    while not all(x.isalpha() or x.isspace() for x in cust) or len(cust) == 0:
        cust = input("Customer Name: ").strip()

    return brand, rate, lic, cust

def handle_search(fleet):
    target = input("Enter License Number: ").strip()
    while True:
        try:
            days = int(input("Enter Days: "))
            break
        except ValueError: print("Enter a whole number.")
    
    for v in fleet:
        if v.license_num == target:
            print(f"\nBILL: {v._customer} owes ${v.calculate_bill(days):.2f}")
            return
    print("No record found.")
from warranty_manager import WarrantyManager


manager = WarrantyManager()


def show_products(products):
    if not products:
        print("\nNo products found.")
        return

    print("\n" + "-" * 105)
    print(
        f"{'ID':<5}"
        f"{'Product':<20}"
        f"{'Brand':<15}"
        f"{'Serial Number':<20}"
        f"{'Purchase Date':<15}"
        f"{'Expiry Date':<15}"
        f"{'Status':<12}"
    )
    print("-" * 105)

    for product in products:
        status = manager.get_warranty_status(product)

        print(
            f"{product['id']:<5}"
            f"{product['product_name'][:18]:<20}"
            f"{product['brand'][:13]:<15}"
            f"{product['serial_number'][:18]:<20}"
            f"{product['purchase_date']:<15}"
            f"{product['expiry_date']:<15}"
            f"{status:<12}"
        )

    print("-" * 105)


def show_claims(claims):
    if not claims:
        print("\nNo claims found.")
        return

    print("\n" + "-" * 105)
    print(
        f"{'ID':<6}"
        f"{'Product':<22}"
        f"{'Serial Number':<20}"
        f"{'Claim Date':<15}"
        f"{'Status':<18}"
        f"{'Issue':<24}"
    )
    print("-" * 105)

    for claim in claims:
        print(
            f"{claim['id']:<6}"
            f"{claim.get('product_name', '-')[:20]:<22}"
            f"{claim.get('serial_number', '-')[:18]:<20}"
            f"{claim['claim_date']:<15}"
            f"{claim['status']:<18}"
            f"{claim['issue_description'][:22]:<24}"
        )

    print("-" * 105)


def register_product():
    print("\n--- Register Product ---")

    try:
        product = manager.register_product(
            input("Product Name: "),
            input("Brand: "),
            input("Serial Number: "),
            input("Seller / Shop Name: "),
            input("Seller Phone: "),
            input("Purchase Date (YYYY-MM-DD): "),
            input("Warranty Duration (Months): ")
        )

        print("\nProduct registered successfully!")
        print(f"Product ID: {product['id']}")
        print(f"Warranty Expiry: {product['expiry_date']}")

    except ValueError as error:
        print(f"\nError: {error}")


def view_products():
    show_products(manager.get_all_products())


def search_products():
    keyword = input("\nEnter product name, brand, or serial number: ")
    show_products(manager.search_products(keyword))


def view_active_warranties():
    show_products(manager.get_warranty_products("Active"))


def view_expired_warranties():
    show_products(manager.get_warranty_products("Expired"))


def submit_claim():
    print("\n--- Submit Warranty Claim ---")

    try:
        product_id = int(input("Enter Product ID: "))

        if product_id <= 0:
            print("Product ID must be greater than zero.")
            return

        product = manager.get_product(product_id)

        if product is None:
            print("Product not found.")
            return

        print(f"Product: {product['product_name']}")
        print(f"Warranty: {manager.get_warranty_status(product)}")

        issue = input("Describe the problem: ")

        claim = manager.submit_claim(product_id, issue)

        print("\nClaim submitted successfully!")
        print(f"Claim ID: {claim['id']}")

    except ValueError as error:
        print(f"\nError: {error}")


def view_claims():
    show_claims(manager.get_claims_with_products())


def search_claims():
    keyword = input("\nEnter product, serial number, or issue: ")
    show_claims(manager.search_claims(keyword))


def update_claim():
    print("\n--- Update Claim ---")

    try:
        claim_id = int(input("Enter Claim ID: "))

        if claim_id <= 0:
            print("Claim ID must be greater than zero.")
            return

        claim = manager.get_claim(claim_id)

        if claim is None:
            print("Claim not found.")
            return

        print(f"Current Status: {claim['status']}")

        status = input(
            "New Status "
            "(Submitted/Under Review/Approved/Rejected/Completed): "
        )

        remarks = input("Remarks: ")

        manager.update_claim(claim_id, status, remarks)

        print("\nClaim updated successfully!")

    except ValueError as error:
        print(f"\nError: {error}")


def show_report():
    report = manager.get_report()

    print("\n========== WARRANTY REPORT ==========")
    print(f"Total Products     : {report['total_products']}")
    print(f"Active Warranties  : {report['active_warranties']}")
    print(f"Expired Warranties : {report['expired_warranties']}")
    print(f"Total Claims       : {report['total_claims']}")

    print("\nClaim Status Summary:")

    for status, count in report["claim_status"].items():
        print(f"{status:<15}: {count}")

    print("=====================================")


def main():
    while True:
        print("\n========================================")
        print("     DIGITAL WARRANTY CLAIMS MANAGER")
        print("========================================")
        print("1. Register Product")
        print("2. View All Products")
        print("3. Search Products")
        print("4. View Active Warranties")
        print("5. View Expired Warranties")
        print("6. Submit Warranty Claim")
        print("7. View All Claims")
        print("8. Search Claims")
        print("9. Update Claim Status")
        print("10. Warranty Report")
        print("11. Exit")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        actions = {
            "1": register_product,
            "2": view_products,
            "3": search_products,
            "4": view_active_warranties,
            "5": view_expired_warranties,
            "6": submit_claim,
            "7": view_claims,
            "8": search_claims,
            "9": update_claim,
            "10": show_report
        }

        if choice == "11":
            print("\nThank you for using the application!")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print("\nInvalid choice. Please select 1 to 11.")


if __name__ == "__main__":
    main()

import calendar
from datetime import date

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_date,
    validate_phone,
    validate_purchase_and_warranty,
    validate_claim_status
)


class WarrantyManager:

    def __init__(self):
        self.products = load_data("products.json")
        self.claims = load_data("claims.json")

    def _next_id(self, records):
        return max(
            (record.get("id", 0) for record in records),
            default=0
        ) + 1

    def calculate_expiry_date(self, purchase_date, months):
        year = purchase_date.year + (purchase_date.month - 1 + months) // 12
        month = (purchase_date.month - 1 + months) % 12 + 1

        day = min(
            purchase_date.day,
            calendar.monthrange(year, month)[1]
        )

        return date(year, month, day)

    def register_product(
        self,
        product_name,
        brand,
        serial_number,
        seller,
        phone,
        purchase_date,
        warranty_months
    ):
        product_name = validate_text(product_name, "Product name")
        brand = validate_text(brand, "Brand")
        serial_number = validate_text(serial_number, "Serial number")
        seller = validate_text(seller, "Seller")
        phone = validate_phone(phone)

        purchase, months = validate_purchase_and_warranty(
            purchase_date,
            warranty_months
        )

        if any(
            product["serial_number"].lower() == serial_number.lower()
            for product in self.products
        ):
            raise ValueError("This serial number is already registered.")

        expiry = self.calculate_expiry_date(purchase, months)

        product = {
            "id": self._next_id(self.products),
            "product_name": product_name,
            "brand": brand,
            "serial_number": serial_number,
            "seller": seller,
            "phone": phone,
            "purchase_date": purchase.isoformat(),
            "warranty_months": months,
            "expiry_date": expiry.isoformat()
        }

        self.products.append(product)
        save_data("products.json", self.products)

        return product

    def get_all_products(self):
        return sorted(self.products, key=lambda item: item["id"])

    def get_product(self, product_id):
        return next(
            (
                product for product in self.products
                if product["id"] == product_id
            ),
            None
        )

    def search_products(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            product for product in self.products
            if keyword in product["product_name"].lower()
            or keyword in product["brand"].lower()
            or keyword in product["serial_number"].lower()
        ]

    def get_warranty_status(self, product):
        expiry = date.fromisoformat(product["expiry_date"])

        if expiry >= date.today():
            return "Active"

        return "Expired"

    def get_warranty_products(self, status):
        return [
            product for product in self.products
            if self.get_warranty_status(product) == status
        ]

    def submit_claim(self, product_id, issue_description):
        product = self.get_product(product_id)

        if product is None:
            raise ValueError("Product not found.")

        if self.get_warranty_status(product) == "Expired":
            raise ValueError("Cannot submit a claim for an expired warranty.")

        issue_description = validate_text(
            issue_description,
            "Issue description"
        )

        claim = {
            "id": self._next_id(self.claims),
            "product_id": product_id,
            "issue_description": issue_description,
            "claim_date": date.today().isoformat(),
            "status": "Submitted",
            "remarks": ""
        }

        self.claims.append(claim)
        save_data("claims.json", self.claims)

        return claim

    def get_all_claims(self):
        return sorted(self.claims, key=lambda item: item["id"])

    def get_claim(self, claim_id):
        return next(
            (
                claim for claim in self.claims
                if claim["id"] == claim_id
            ),
            None
        )

    def get_claims_with_products(self):
        results = []

        for claim in self.claims:
            product = self.get_product(claim["product_id"])

            if product:
                results.append({
                    **claim,
                    "product_name": product["product_name"],
                    "serial_number": product["serial_number"]
                })

        return results

    def search_claims(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            claim for claim in self.get_claims_with_products()
            if keyword in claim["product_name"].lower()
            or keyword in claim["serial_number"].lower()
            or keyword in claim["issue_description"].lower()
        ]

    def update_claim(self, claim_id, status, remarks):
        claim = self.get_claim(claim_id)

        if claim is None:
            return None

        status = validate_claim_status(status)
        remarks = remarks.strip()

        claim["status"] = status
        claim["remarks"] = remarks

        save_data("claims.json", self.claims)

        return claim

    def get_report(self):
        status_counts = {
            "Submitted": 0,
            "Under Review": 0,
            "Approved": 0,
            "Rejected": 0,
            "Completed": 0
        }

        for claim in self.claims:
            status = claim.get("status")

            if status in status_counts:
                status_counts[status] += 1

        return {
            "total_products": len(self.products),
            "active_warranties": len(
                self.get_warranty_products("Active")
            ),
            "expired_warranties": len(
                self.get_warranty_products("Expired")
            ),
            "total_claims": len(self.claims),
            "claim_status": status_counts
        }

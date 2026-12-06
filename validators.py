from datetime import datetime, date


def validate_text(value, field):
    value = value.strip()

    if not value:
        raise ValueError(f"{field} cannot be empty.")

    return value


def validate_date(value, field):
    try:
        parsed = datetime.strptime(value, "%Y-%m-%d").date()
        return parsed
    except ValueError:
        raise ValueError(f"{field} must use YYYY-MM-DD format.")


def validate_purchase_and_warranty(purchase_date, warranty_months):
    purchase = validate_date(purchase_date, "Purchase date")

    if purchase > date.today():
        raise ValueError("Purchase date cannot be in the future.")

    try:
        months = int(warranty_months)

        if months < 0 or months > 120:
            raise ValueError

    except ValueError:
        raise ValueError("Warranty must be between 0 and 120 months.")

    return purchase, months


def validate_phone(value):
    value = value.strip()

    if value and (not value.isdigit() or not 7 <= len(value) <= 15):
        raise ValueError("Enter a valid phone number.")

    return value


def validate_claim_status(value):
    statuses = [
        "Submitted",
        "Under Review",
        "Approved",
        "Rejected",
        "Completed"
    ]

    for status in statuses:
        if value.strip().lower() == status.lower():
            return status

    raise ValueError("Invalid claim status.")

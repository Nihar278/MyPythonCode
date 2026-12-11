# Implement exception handling in the loan.py file


def check_eligibility(customer):
    try:
        age = int(customer["age"])
        income = float(customer["income"])
        active = customer["active"]

        if age < 0 or income < 0:
            raise ValueError("Age and income cannot be negative.")

        if age >= 18 and income >= 50000 and active:
            return "Eligible"

        return "Not Eligible"

    except KeyError as e:
        raise ValueError(f"Missing customer field: {e}")

    except (TypeError, ValueError) as e:
        raise ValueError(f"Invalid customer data: {e}")


def calculate_eligibility_percentage(eligible, total):
    if total == 0:
        return 0

    return (eligible / total) * 100

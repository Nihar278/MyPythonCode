#Build a Customer Eligibility Checker with these requirements:
#1. Ask the customer for their name.
#2. Ask their age.
#3. Ask their monthly income.
#4. Ask whether their account is active.
#5. Use conditions to check eligibility.
#6. Display an appropriate result.
#7. Create a list containing at least four customers.
#8. Use a for loop to check all four customers.

customers = [
    {"name": "Rahul", "age": 25, "income": 45000, "active": True},
    {"name": "Priya", "age": 17, "income": 50000, "active": True},
    {"name": "Papali", "age": 36, "income": 60000, "active": True},
    {"name": "Nihar", "age": 37, "income": 70000, "active": True},
]

def check_eligibility(customer):
    if (
        customer["age"] >= 18
        and customer["income"] >= 50000
        and customer["active"]
    ):
        return "Eligible"

    return "Not Eligible"

for customer in customers:
    name = customer["name"]
    age = customer["age"]
    income = customer["income"]
    active = customer["active"]
    eligibility = check_eligibility(customer)

    # Print eligibility result
    print(f"{name} is {eligibility} for the loan.")

#4. Senior developer challenge
#Let's take your code one step further.

#Build a loan eligibility report with:
#1. Total customers.
#2. Eligible customers.
#3. Not eligible customers.
#4. Total eligible loan applicants.
#5. Eligibility percentage.

#1. Total customers.
print(f"Total Customers : {len(customers)}")
print(f"Eligible customers : {sum(1 for customer in customers if check_eligibility(customer)=='Eligible')}")
print(f"Not Eligible customers : {sum(1 for customer in customers if check_eligibility(customer)=='Not Eligible')}")
print(f"Total Eligible Loan Applications : {sum(1 for customer in customers if check_eligibility(customer)=='Eligible')}")
print(f"Eligibility Percentage : {sum(1 for customer in customers if check_eligibility(customer)=='Eligible')/len(customers)*100}%")

    
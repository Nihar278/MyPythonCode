#Day5 Dictinaries and functions
# 1. Dictionaries — storing key-value pairs
# Access dictionary values
# A dictionary is a collection which is unordered, changeable and indexed.
# Dictionaries are written with curly brackets, and they have keys and values.
# Access dictionary values by referring to its key name, inside square brackets.
customer = {
    "name": "Rahul",
    "age": 25,
    "income": 45000,
    "active": True
}
print(customer["name"])
print(customer["age"])
print(customer["income"])
print(customer.get("name"))  # Using get() method to access value
print(customer.get("age"))
print(customer.get("income"))
print(customer.get("name"))
print(customer.get("name", "Not Available"))
##=========##
print("======================")
customers = [
    {"name": "Rahul", "city": "Hyderabad"},
    {"name": "Priya", "city": "Mumbai"},
    {"name": "Nihar", "city": "Hyderabad"}
]

hyderabad_customers = [
    customer["name"]
    for customer in customers
    if customer["city"] == "Hyderabad"
]

print(hyderabad_customers)

#Add and update dictionary values
customer["city"] = "Hyderabad"

customer["income"] = 50000

print(customer)
# Remove dictionary values
customer.pop("active")

print(customer)

print(customer.keys())
print(customer.values())
print(customer.items())

#Loop through a dictionary
for key, value in customer.items():
    print(key, ":", value)

# Nested dictionaries.  --> A nested dictionary is a dictionary inside another dictionary.
customers = {
    "C001": {
        "name": "Rahul",
        "age": 25,
        "income": 45000
    },
    "C002": {
        "name": "Priya",
        "age": 28,
        "income": 60000
    }
}
print(customers["C001"]["name"])
print(customers["C002"]["income"])

# 2. Functions — reusable blocks of code

#1. What is a function?
#A function is a reusable block of code that performs a particular task.

#Imagine calculating loan eligibility for 100 customers.

#Without functions, you might repeat the same if-else logic 100 times.

#With a function, you write the logic once and reuse it.

def function_name():
    # Your code
    print("Hello World")

function_name()

#2. Function with parameters --> Parameters allow you to pass information into a function.
def greet_customer(name):
    print(f"Hello {name}, welcome!")

greet_customer("Rahul")
greet_customer("Priya")

#Function with multiple parameters
def calculate_total_loan(principal, interest):
    total = principal + interest
    print("Total Loan Amount:", total)

calculate_total_loan(100000, 10000)

#Understanding return
#This is one of the most important concepts in Python.

#Compare these two examples.

#Example A — print

def calculate_total(a, b):
    print(a + b)

result = calculate_total(10, 20)
print(result)

def calculate_total(a, b):
    return a + b

result = calculate_total(10, 20)
print(result)

#. The returned value can be stored, reused, or passed to another function.

##Remember:
#- print() displays information.
#- return sends a value back to the caller.

## Business example — loan eligibility function
def check_eligibility(customer):

    if (
        customer["age"] >= 18
        and customer["income"] >= 50000
        and customer["active"]
    ):
        return "Eligible"

    return "Not Eligible"


customer = {
    "name": "Rahul",
    "age": 25,
    "income": 60000,
    "active": True
}
customers = [
    {
        "name": "Rahul",
        "age": 25,
        "income": 45000,
        "active": True
    },
    {
        "name": "Priya",
        "age": 28,
        "income": 60000,
        "active": True
    },
    {
        "name": "Nihar",
        "age": 37,
        "income": 70000,
        "active": True
    }
]


def check_eligibility(customer):

    if (
        customer["age"] >= 18
        and customer["income"] >= 50000
        and customer["active"]
    ):
        return "Eligible"

    return "Not Eligible"


def display_customer_report(customers):

    for customer in customers:

        status = check_eligibility(customer)

        print(
            f"{customer['name']} "
            f"- {status}"
        )


display_customer_report(customers)
result = check_eligibility(customer)

print(result)

##Your Day 5 assignments
#Complete these in VS Code. Use your own logic first.

#Task 1 — Dictionary basics
#Beginner

#Create a customer dictionary containing:

#- Name
#- Age
#- Income
#- City
#- Active status
customersq = {
    "name": "Rahul",
    "age": 25,
    "income": 60000,
    "city": "Delhi",
    "active": True
}

#Then:
#1. Print the customer's name.
print(customersq["name"])
#2. Update their income.
customersq["income"] = 65000
#3. Add an email field.
customersq["email"] = "rahul@example.com"
#4. Remove the city field.
#del customersq["city"]
customersq.pop("city", None)  # Using pop with default value to avoid KeyError
#5. Print all key-value pairs.
print(customersq.items())
for key, value in customersq.items():
    print(f"{key}: {value}")


## Assigment 2 — Functions and eligibility checker
#Intermediate
#Requirements:
#1. Accept monthly revenue as an argument.
#2. Calculate annual revenue.
#3. Return the result.
#4. Call the function with monthly revenue of ₹100,000.
#5. Print the annual revenue.
# Expected result : Annual Revenue: 1200000

def calculate_annual_revenue(monthly_revenue):
    return monthly_revenue * 12

annual_revenue = calculate_annual_revenue(100000)
print(f"Annual Revenue: {annual_revenue}")

# Real-world FDE challenge
#Practical project

#Build a customer loan eligibility management system.
customers = [
    {
        "name": "Rahul",
        "age": 25,
        "income": 45000,
        "active": True
    },
    {
        "name": "Priya",
        "age": 28,
        "income": 60000,
        "active": True
    },
    {
        "name": "Nihar",
        "age": 37,
        "income": 70000,
        "active": True
    },
    {
        "name": "Amit",
        "age": 30,
        "income": 80000,
        "active": False
    }
]
#Requirements:

#1. Create check_eligibility(customer) that returns Eligible or Not Eligible.
def check_eligibility(customer):
    if (
        customer["age"] >= 18
        and customer["income"] >= 50000
        and customer["active"]
    ):
        return "Eligible"
    return "Not Eligible"
#2. Create display_customer_report(customers) to display every customer's name and eligibility.
def display_customer_report(customers):
    for customer in customers:
        status = check_eligibility(customer)
        print(f"{customer['name']} - {status}")
#3. Create count_eligible_customers(customers) that returns the total eligible customers.
def count_eligible_customers(customers):
    return sum(1 for customer in customers if check_eligibility(customer) == "Eligible")
#4. Calculate the eligibility percentage.
def calculate_eligibility_percentage(customers):
    total_customers = len(customers)
    if total_customers == 0:
        return 0
    eligible_customers = count_eligible_customers(customers)
    return (eligible_customers / total_customers) * 100
#5. Print a final business report.
def print_business_report(customers):
    display_customer_report(customers)
    total_customers = len(customers)
    eligible_customers = count_eligible_customers(customers)
    eligibility_percentage = calculate_eligibility_percentage(customers)
    print(f"\nFinal Business Report:")
    print(f"Total Customers: {total_customers}")
    print(f"Eligible Customers: {eligible_customers}")
    print(f"Eligibility Percentage: {eligibility_percentage:.2f}%")

print_business_report(customers)
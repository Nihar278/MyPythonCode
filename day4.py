#1. Lists — storing multiple values
##A list stores multiple items in a single variable.
#List indexing starts at 0.
#Lists are changeable (mutable)
#Lists allow duplicate values.

customers = ["Rahul", "Priya"]

# Add a customer
customers.append("Nihar")
print(customers)

# Insert at a specific position
customers.insert(1, "Papali")
print(customers)

# Remove a customer
customers.remove("Rahul")
print(customers)

# Remove the last customer
customers.pop()

# Sort customers
customers.sort()

print(customers)

print(len(customers))
print("Priya" in customers)
print(f"Priya's position in the list is {customers.index('Priya')}")
print("======================")

###############2. Tuples — storing multiple values
##A tuple is similar to a list, but you cannot modify its elements after creation (immutable)
##A tuple is a collection which is ordered and unchangeable.
##Tuples allow duplicate values.    
## When to use tuples: When you want to keep a collection of values fixed, such as coordinates or fixed business configuration.
print("Tuples")
print("======================")
business_details = ("Tech Solutions", "Hyderabad", 50)

print(business_details)
print(business_details[0])
print(business_details[1])

print("======================")
print("Sets")
print("======================")

################3. Sets — storing multiple values
##A set is a collection which is unordered and unindexed.
##Sets are written with curly brackets.
##Sets are mutable, but they cannot contain duplicate values.
##Output (order may vary):
business_set = {"Tech Solutions", "Hyderabad", 50, 50}
print(business_set) 

customer_cities = {
    "Hyderabad",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Mumbai"
}

print(customer_cities)

customer_cities.add("Bangalore")
print(f" After adding Bangalore: {customer_cities}")

customer_cities.remove("Delhi")

print(f" After removing Delhi: {customer_cities}")
print(len(customer_cities))

print("======================")
print("Dictionaries")
print("======================")
################4. Dictionaries — storing key-value pairs
##A dictionary is a collection which is unordered, changeable and indexed.
##Dictionaries are written with curly brackets, and they have keys and values.
customers = ["Rahul", "Priya", "Papali"]

# Add new customers
customers.append("Nihar")
customers.append("Amit")

# Display all customers
print("All Customers:")

for customer in customers:
    print(customer)

# Total customers
print("Total Customers:", len(customers))

# Check if a customer exists
if "Nihar" in customers:
    print("Nihar is registered")

# Store unique cities
cities = {"Hyderabad", "Mumbai", "Delhi", "Hyderabad"}

print("Unique Cities:", cities)


#######Task 1 — Easy
#Beginner

#Create a list of 5 customer names.
customer_names =['Rahul', 'Priya', 'Papali', 'Nihar', 'Amit']
#- Print the first customer.
print(customer_names[0])
#- Print the last customer.
print(customer_names[-1])
#- Add one new customer.
customer_names.append("Suresh")
#- Remove one customer.
customer_names.remove("Rahul")
#- Print the total number of customers.
print("Total Customers:", len(customer_names))  

#### Task 2 — Intermediate
print("=========Task 2 — Intermediate=============")

loan_amounts = [50000, 75000, 100000, 50000, 150000]
#- Print the total loan amount.
print("Total Loan Amount:", sum(loan_amounts))
#- Find the highest loan amount.
print("Highest Loan Amount:", max(loan_amounts))
#- Find the lowest loan amount.
print("Lowest Loan Amount:", min(loan_amounts))
#Sort the loan amounts.
loan_amounts.sort()
print("Sorted Loan Amounts:", loan_amounts)
#Convert the list into a set to remove duplicates
#loan_set = set(loan_amounts)
print("Unique Loan Amounts:", set(loan_amounts))

print("=========Task 3 — Real-world challenge FDE practice.====")

#Build a simple customer management system

customers = [
    {"name": "Rahul", "city": "Hyderabad"},
    {"name": "Priya", "city": "Mumbai"},
    {"name": "Nihar", "city": "Hyderabad"}
]

#Print all customer names.
for customer in customers:
    print(customer["name"])

#Count total customers.
print("Total Customers:", len(customers))

#Find all unique cities using a set.
unique_cities = [customer["city"] for customer in customers]
unique_cities = set(unique_cities)
print("Unique Cities:", unique_cities)

#Add a new customer.
customers.append({"name": "Amit", "city": "Delhi"})
#new_customer = {"name": "Amit", "city": "Delhi"}
#customers.append(new_customer)

#Print the updated customer list.
print("Updated Customer List:")
for customer in customers:
    print(f"- {customer['name']} from {customer['city']}")


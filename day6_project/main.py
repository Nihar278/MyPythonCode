import calculator
from loan import check_eligibility

customer = {
    "name": "Rahul",
    "age": 25,
    "income": 60000,
    "active": True
}

result = check_eligibility(customer)

print(f"{customer['name']} - {result}")

##In main.py:
#1. Import both functions.
import calculator
#2. Call add(10, 20).
result1 = calculator.add(10, 20)
#3. Call multiply(10, 20).
result2 = calculator.multiply(10, 20)
#4. Print both results.
print(f"Addition: {result1}")
print(f"Multiplication: {result2}")

##Requirements:
#1. Divide a by b.
result3 = calculator.divide(100, 10)
#2. Handle ZeroDivisionError.
try:
    result3 = calculator.divide(100, 10)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
#3. Handle TypeError.
try:
    result3 = calculator.divide(100, 10)
except TypeError:
    print("Error: Invalid input types.")
#4. Return the result when successful.
print(f"Division: {result3}")
#5. Test with divide_numbers(100, 10) and divide_numbers(100, 0).
try:
    result4 = calculator.divide(100, 10)
    print(f"Division: {result4}")
    result5 = calculator.divide(100, 0)
    print(f"Division: {result5}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")   


##Task 3 — Real-world FDE challenge
##Practical project

##Build a customer loan eligibility management system 
#1. Create check_eligibility(customer) that returns Eligible or Not Eligible.
# Define customers list directly if customer.py does not exist
from loan import check_eligibility
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
#2. Create display_customer_report(customers) to display every customer's name and eligibility.
def display_customer_report(customers):
    """
    Display a report of each customer's name and their loan eligibility.

    Parameters:
        customers (list): List of customer dictionaries. 
            Each dictionary must contain the keys: 'name', 'age', 'income', and 'active'.
    """
    print("Customer Report:")
    for cust in customers:
        eligibility = check_eligibility(cust)
        print(f"Name: {cust['name']}, Eligibility: {eligibility}")

def count_eligible_customers(customers):
    """
    Count the number of eligible customers in the provided list.

    Parameters:
        customers (list): List of customer dictionaries.

    Returns:
        int: The number of customers who are eligible.
    """
    count = 0
    for cust in customers:
        if check_eligibility(cust) == "Eligible":
            count += 1
    return count
    #return count

#4. Calculate the eligibility percentage.
def calculate_eligibility_percentage(customers):
    total_customers = len(customers)
    eligible_customers = count_eligible_customers(customers)
    return (eligible_customers / total_customers) * 100 if total_customers > 0 else 0

#5. Print a final business report. call the generate_pdf_report to generate a PDF report of customer eligibility.
def print_business_report(customers):
    print("Final Business Report:")
    print(f"Total Customers: {len(customers)}")
    print(f"Eligible Customers: {count_eligible_customers(customers)}")
    print(f"Eligibility Percentage: {calculate_eligibility_percentage(customers):.2f}%")
    
#6. Generate a html report using the reportlab library.
def generate_pdf_report(customers, filename="customer_report.pdf"):
    """
    Generate a PDF report of customer eligibility.

    Parameters:
        customers (list): List of customer dictionaries.
        filename (str): The name of the PDF file to be created.
    """
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    c.setFont("Helvetica", 12)
    
    c.drawString(100, height - 50, "Customer Eligibility Report")
    
    y_position = height - 80
    for cust in customers:
        eligibility = check_eligibility(cust)
        c.drawString(100, y_position, f"Name: {cust['name']}, Eligibility: {eligibility}")
        y_position -= 20
    
    c.save()

#7. Call display_customer_report(customers) and print_business_report(customers). generate PDF report
if __name__ == "__main__":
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

    display_customer_report(customers)
    print_business_report(customers)
    generate_pdf_report(customers)
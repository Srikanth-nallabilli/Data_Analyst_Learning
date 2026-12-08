print("I am learning Python")
print("I want to become a Data Analyst")
print("I live in the UK")
print(100)
print(100 + 200)
print("100 + 200")
print("--------------------")
print("DAILY TRANSACTION REPORT")
print("--------------------")
print("Transaction 1:", 500)
print("Transaction 2:", 1200)
print("Transaction 3:", 800)
print("Total amount:", 500 + 1200 + 800)
print("Number of transactions:", 3)
print("Average amount:", (500 + 1200 + 800) / 3)
print("Monthly expenses report")
print("rent:",300)
print("food:",200)
print("transport:",100)
print("total expenses:",(300 + 200 + 100))
print("remaining salary:", 2000-(300 + 200 + 100))
#Topic 3 - Comments

# Daily sales report
print("DAILY SALES REPORT")

#Display individual sales
print("Monday:", 500)
# print("Tuesday:", 700)
print("Wednesday:", 800)

# Calculate total sales
print("Total sales:", 500+700+800)

# Calculate average sales
print("Average sales:", (500+700+800)/3)
# Daily sales report
print("Laptop:", 800)
print("Mobile:", 500)
print("Head phones:", 100)
#Calculate total sales
print("Total sales:", 800+500+100)
#Calculate average sales
print("Average sales:", (800+500+100)/3)

# Topic 4 - Variables

rent = 300
food = 200
transport = 100
salary = 2000

# Calculate expenses
total_expenses = rent + food + transport

# Calculate remaining salary
remaining_salary = salary - total_expenses

print("MONTHLY EXPENSE REPORT")
print("Salary:", salary)
print("Rent:", rent)
print("Food:", food)
print("Transport:", transport)
print("Total expenses:", total_expenses)
print("Remaining salary:", remaining_salary)

salary=2000
rent=300
food=200
#calculate expenses 
expenses=rent+food
#caclulate remaining 
remaining=salary-expenses
print(remaining) #1500
# Topic 5 - Data Types

customer_name = "John"
customer_age = 25
purchase_amount = 149.99
is_member = True
phone_number = None

# Display customer information
print("CUSTOMER REPORT")
print("Name:", customer_name)
print("Age:", customer_age)
print("Purchase amount:", purchase_amount)
print("Membership:", is_member)
print("Phone number:", phone_number)

# Identify data types
print(type(customer_name))
print(type(customer_age))
print(type(purchase_amount))
print(type(is_member))
print(type(phone_number))

employee_name = "david"
employee_id = "EMP001"
Age = 28
monthly_salary = 2750.75
permanent_employee = True
bonus = 250.75
leaving_date = None
#Display employee information
print("EMPLOYEE REPORT")
print("Name:", employee_name)
print("ID:", employee_id)
print("Age:", Age)
print("monthly salary:", monthly_salary)
print("Permanent employee:", permanent_employee)
print("Bonus:", bonus)
print("Leaving date:", leaving_date)

# Identify data types
print(type(employee_name))
print(type(employee_id))
print(type(Age))
print(type(monthly_salary))
print(type(permanent_employee))
print(type(bonus))
print(type(leaving_date))
# Calculate total monthly payment
total_payment = monthly_salary + bonus

print("Total monthly payment:", total_payment)

# Topic 6 - Type Conversion

# Raw sales data
laptop_sales = "800"
mobile_sales = "500"
headphone_sales = "100"

# Check original data type
print("Before conversion:", type(laptop_sales))

# Convert strings into integers
laptop_sales = int(laptop_sales)
mobile_sales = int(mobile_sales)
headphone_sales = int(headphone_sales)

# Check converted data type
print("After conversion:", type(laptop_sales))

# Calculate sales
total_sales = laptop_sales + mobile_sales + headphone_sales
average_sales = total_sales / 3

# Display report
print("SALES REPORT")
print("Total sales:", total_sales)
print("Average sales:", average_sales)
a = 100
b = "200"

# print(a+b)

# Type conversion revision

print(int(45.75))
print(float("45.75"))
print(int(float("45.75")))

print(bool(""))
print(bool(" "))
print(bool("0"))
print(bool(0))

# Test the error
# print(int("45.75"))

# Topic 6 - Independent Coding Challenge
# Employee Income Report

employee_number = 101
employee_name = "David"
montly_salary = "2500.50"
bonus = "350.75"
montly_expenses = "1200"
working_days = "25"

monthly_salary = float(montly_salary)
bonus = float(bonus)
monthly_expenses = int(montly_expenses)
working_days = int(working_days)
print ("emp"+str("employee_number"))

#total income
total_income = monthly_salary + bonus
print("Total income:", total_income)
remaining_salary = total_income - monthly_expenses
print("Remaining salary:", remaining_salary)
average_daily_income = total_income / working_days
print("Average daily income:", average_daily_income)
# Employee details
print("Employee name:", employee_name)
print("Monthly salary:", monthly_salary)
print("Bonus:", bonus)
print("Monthly expenses:", monthly_expenses)
print("Working days:", working_days)

# Verify converted data types
print(type(monthly_salary))
print(type(bonus))
print(type(monthly_expenses))
print(type(working_days))

# Topic 7 - Arithmetic Operators
# Retail Sales Analysis

product_price = 25
units_sold = 120
total_expenses = 1800
units_per_box = 7

# Financial calculations
revenue = product_price * units_sold
profit = revenue - total_expenses
profit_margin = (profit / revenue) * 100

# Packaging calculations
full_boxes = units_sold // units_per_box
remaining_units = units_sold % units_per_box

# Display report
print("RETAIL SALES REPORT")
print("Revenue:", revenue)
print("Profit:", profit)
print("Profit margin:", profit_margin)
print("Full boxes:", full_boxes)
print("Remaining units:", remaining_units)

# Monthly sales report

product_name = "Headphones"
selling_price = 45.5
cost_price = 25.5
units_sold = 150
delivery_expenses = 300
units_per_box = 8
number_of_days = 5

# Financial calculations
revenue = selling_price * units_sold
product_cost = cost_price * units_sold
total_expenses = product_cost + delivery_expenses
profit = revenue - total_expenses
profit_margin = (profit / revenue) * 100
average_daily_revenue = revenue / number_of_days
number_of_full_boxes = units_sold // units_per_box
remaining_units = units_sold % units_per_box

# Display report
print("MONTHLY SALES REPORT")
print("revenue:", revenue)
print("product cost:", product_cost)
print("total expenses:", total_expenses)
print("profit:", profit)
print("profit margin:", profit_margin)
print("average daily revenue:", average_daily_revenue)
print("number of full boxes:", number_of_full_boxes)
print("remaining units:", remaining_units)

# Topic 8 - User Input
# Interactive Salary Calculator

employee_name = input("Enter employee name: ")
monthly_salary = float(input("Enter monthly salary: "))
bonus = float(input("Enter bonus: "))
expenses = float(input("Enter monthly expenses: "))

# Calculate income and savings
total_income = monthly_salary + bonus
savings = total_income - expenses
savings_percentage = (savings / total_income) * 100

# Display report
print("EMPLOYEE SALARY REPORT")
print("Employee name:", employee_name)
print("Total income:", total_income)
print("Savings:", savings)
print("Savings percentage:", savings_percentage)

# --- Supermarket Billing System ---

customer_name = input("Enter customer name: ")
product_name = input("Enter product name: ")
price_per_unit = float(input("Enter price per unit: "))
quantity = int(input("Enter quantity: "))
discount_percentage = float(input("Enter discount percentage: "))
delivery_charge = float(input("Enter delivery charge: "))
units_per_box = int(input("Enter units per box: "))

# 2. Perform billing calculations
subtotal = price_per_unit * quantity
discount_amount = subtotal * (discount_percentage / 100)
final_bill = (subtotal - discount_amount) + delivery_charge

# 3. Perform packaging calculations using floor division and modulo
full_boxes = quantity // units_per_box
remaining_units = quantity % units_per_box

# 4. Display the complete billing report
print("\nSUPERMARKET BILLING REPORT")
print(f"Customer name: (customer_name)")
print(f"Product name: (product_name)")
print(f"Quantity: (quantity)")
print(f"Subtotal: (subtotal)")
print(f"Discount amount: (discount_amount)")
print(f"Delivery charge: (delivery_charge)")
print(f"Final bill: (final_bill)")
print(f"Full boxes: (full_boxes)")
print(f"Remaining units: (remaining_units)")

from logging import config


sales = 5000
sales == 5000

# day 2 comparison operators
actual_sales = 7500
target_sales =5000

print(actual_sales == target_sales)
print(actual_sales != target_sales)
print(actual_sales > target_sales)
print(actual_sales < target_sales)
print(actual_sales >= target_sales)
print(actual_sales <= target_sales)

# Employee performance analysis
employee_name = input("Enter employee name: ")
monthly_salary = float(input("Enter monthly salary: "))
monthly_bonus = float(input("Enter monthly bonus: "))
tasks_completed = int(input("Enter number of tasks completed: "))
target_tasks = int(input("Enter target number of tasks: "))
days_attended = int(input("Enter number of days attended: "))
required_attendance_days = int(input("Enter required number of attendance days: "))
performance_rating = float(input("Enter performance rating: "))
minimum_performance_rating = float(input("Enter minimum performance rating: "))

# Performance evaluation
total_earnings = monthly_salary + monthly_bonus
task_difference = tasks_completed - target_tasks
attendance_percentage = (days_attended / required_attendance_days) * 100

# performance comparisons

tasks_target_met = tasks_completed >= target_tasks
attendance_target_met = days_attended == required_attendance_days
performance_rating_met = performance_rating > minimum_performance_rating
task_difference_met = tasks_completed < target_tasks
bonus_earned = monthly_bonus != 0
total_earnings_met = total_earnings <= 3500

#expected output
print("\nEMPLOYEE PERFORMANCE REPORT")
print(f"Employee name: {employee_name}")
print(f"monthly salary: {monthly_salary}")
print(f"monthly bonus: {monthly_bonus}")
print(f"total earnings: {total_earnings}")
print(f"task difference: {task_difference}")
print(f"attendance percentage: {attendance_percentage}")

print("\nPERFORMANCE ANALYSIS")
print(f"Tasks target met: {tasks_target_met}")
print(f" Full Attendance: {attendance_target_met}")
print(f"Performance above minimum: {performance_rating_met}")
print(f"below task target: {task_difference_met}")
print(f"bonus different from zero: {bonus_earned}")
print(f"earnings within limit: {total_earnings_met}")

#logical operators
salary = float(input("Enter salary: "))
credit_score = int(input("Enter credit score: "))
loan_eligible = (salary >= 2500) and (credit_score >= 700)
print(f"Loan eligibility: {loan_eligible}")

# Customer performance and risk analysis
customer_name = input("Enter customer name: ")
total_spending = float(input("Enter total spending: "))
total_orders = int(input("Enter total orders: "))
returned_orders = int(input("Enter number of returned orders: "))
days_since_last_purchase = int(input("Enter days since last purchase: "))
customer_rating = float(input("Enter customer rating: "))

#calculations
average_order_value = total_spending / total_orders
return_percentage = (returned_orders / total_orders) * 100

#comparisons
premium_customer = ( total_spending >= 500) and (total_orders > 10)
discount_eligible = (total_spending >= 1000) or (total_orders > 10)
inactive_customer = (days_since_last_purchase > 30) 
active_customer = (not inactive_customer)
high_return_risk = (return_percentage > 10) and (total_orders >= 5)
valuable_customer = premium_customer and (customer_rating >= 4.0 or active_customer)

#expected output
print("\nCUSTOMER PERFORMANCE REPORT")
print(f"Customer name: {customer_name}")
print(f"Total orders: {total_orders}")
print(f"Average order value: {average_order_value}")
print(f"Return percentage: {return_percentage}")

print("\nCUSTOMER ANALYSIS")
print(f"Premium customer: {premium_customer}")
print(f"Discount eligible: {discount_eligible}")
print(f"Inactive customer: {inactive_customer}")
print(f"Active customer: {active_customer}")
print(f"High return risk: {high_return_risk}")
print(f"Valuable customer: {valuable_customer}")
salary = 3000
credit_score = 750

if salary >= 2500 and credit_score >= 700:
    print("Loan approved")
else:
    print("Loan rejected")
if salary >= 2500 or credit_score >= 700:
    print("Loan approved")

    # Store performance analysis

store_name = input("Enter store name: ")
monthly_revenue = float(input("Enter monthly revenue: "))
monthly_expenses = float(input("Enter monthly expenses: "))
revenue_target = float(input("Enter revenue target: "))
total_customers = int(input("Enter total number of customers: "))
customer_satisfaction_rating = float(input("Enter customer satisfaction rating: "))

#calculations
monthly_profit = monthly_revenue - monthly_expenses
profit_margin = (monthly_profit / monthly_revenue) * 100
target_achievement_percentage = (monthly_revenue / revenue_target) * 100
average_customer_spending = monthly_revenue / total_customers

#classifications
if target_achievement_percentage >= 120:
    print("Outstanding performance")
elif( target_achievement_percentage >= 100):
    print("Target achieved")
elif( target_achievement_percentage >= 80):
    print("needs improvement")
else:
    print("Poor performance")
if monthly_profit > 0:
    print("profitable")
elif monthly_profit == 0:
    print("break-even")
else:
    print("loss-making")
if customer_satisfaction_rating >= 4.5:
    print("Excellent")
elif( customer_satisfaction_rating >= 4.0):
    print("Good")
elif( customer_satisfaction_rating >= 3.0):
    print("Average")
else:
    print("Poor")

#bonus eligibility
if target_achievement_percentage >= 100 and profit_margin >= 20 and customer_satisfaction_rating >= 4.0:
    print("Bonus eligible")
else:
    print("bonus rejected")

#final print statements
print("\nSTORE PERFORMANCE REPORT")
print(f"Store name: {store_name}")
print(f"Monthly revenue: {monthly_revenue}")
print(f"Monthly expenses: {monthly_expenses}")
print(f"Monthly profit: {monthly_profit}")
print(f"Profit margin: {profit_margin}")
print(f"target achievement{target_achievement_percentage}")
print(f"average customer spending: {average_customer_spending}")


transaction_amount = float(input("Enter transaction amount: "))
risk_score = int(input("Enter risk score: "))

if transaction_amount >= 10000:
    if risk_score >= 70:
        print("High risk - Manual review required")
    else:
        print("Large transaction - Standard review")
else:
    print("Normal transaction")

# delivery changes scenario
customer_name = input("enter customer name")
order_amount = float(input("enter order amount"))
membership_status = (input("enter membership status (yes/no):")).strip().lower()== "yes"
available_stock = int(input("enter available stock"))
quantity_ordered = int(input("enter quantity ordered"))
expected_delivery_days = int(input("expected date for delivery"))
actual_delivery_days = int(input("Actual delivery days"))

# conditions 
if available_stock >= quantity_ordered:
     if order_amount >= 100:
         order_status="high-value order confirmed"
     else:
        order_status="standard order confirmed"
else:
    order_status="order rejected insufficient stock"

# discount eligible
if membership_status== "yes":
    if order_amount>=100:
        discount_percentage=15
    else:
     discount_percentage=5
else:
 if order_amount>=200:
    discount_percentage=10
 else:
    discount_percentage=0

 # delivery charges
 if membership_status=="yes":
        delivery_charge = 0
 else:
    if order_amount>=50:
        delivery_charge = 0
    else:
         deliveru_charge = 5

 # delivery performance

delivery_delay = actual_delivery_days - expected_delivery_days
if delivery_delay>0:
    if delivery_delay>3:
     delivery_performance = "serverely delayed"
    else:
        delivery_performance = "delayed"
else:
    if delivery_delay==0:
      delivery_performance ="On time"
    else:
        delivery_performance= "early delivery"

# financial calculations
discount_amount = (order_amount * discount_percentage)/100
discounted_amount = order_amount - discount_amount
if available_stock >= quantity_ordered:
 final_payable_amount = discounted_amount + delivery_charge
 remaining_stock = available_stock - quantity_ordered
else:
     final_payable_amount=0
     remaining_stock= available_stock

 # expected output

print("\norder performanc report")
print(f"customer name:{customer_name}")
print(f"order amount:{order_amount:.2f}")
print(f"membership status:{membership_status}")
print(f"quantity order:{quantity_ordered}")

print("\norder analysis")

print(f"order status:{order_status}")
print(f"discount percentage: {discount_percentage:.2f}")
print(f"discount amount:{discount_amount:.2f}")
print(f"delivery charge:{delivery_charge:.2f}")
print(f"final payable amount:{final_payable_amount:.2f}")
print(f"remaining stock:{remaining_stock}")

print("\n delivery analysis")

print(f"expected delivery days:{expected_delivery_days}")
print(f"actual delivery days:{actual_delivery_days}")
print(f"delivery delay:{delivery_delay}")
print(f"delivery status:{delivery_performance}")

# employee promotions
years_of_experience=int(input("years of experience"))
performance_rating=float(input("performance_rating"))
attendance_percentage=float(input("attendance_percentage"))

if years_of_experience>=2:
    if performance_rating>=4:
        if attendance_percentage>=90:
            print("promotion approved")
        else:
            print("rejected - low attendance")
    else:
        print("rejected- low performance")
else:
    print("rejected- insufficent experience")

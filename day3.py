working_hours = [8, 7, 9, 6, 8, 10]
total_working_hours = 0
for hours in working_hours:
    total_working_hours += hours

print(f"total working hours:{total_working_hours:.2f}")

daily_sales = [450,1200,800,1500,300,2000,1000]
total_days = 0
target_achieved = 0
target_not_achieved = 0
for sales in daily_sales:
    total_days += 1
    if sales >= 1000:
        target_achieved +=1
    else:
        target_not_achieved += 1

print(f"Total days: {total_days}")
print(f"Target achieved: {target_achieved}")
print(f"Target not achieved: {target_not_achieved}")

# example
daily_sales = [1200, 850, 1500, 600, 2000]

total_sales = 0
total_days = 0

for sales in daily_sales:
    total_sales += sales
    total_days += 1

average_sales = total_sales / total_days

print(f"Total sales: £{total_sales:.2f}")
print(f"Total days: {total_days}")
print(f"Average sales: £{average_sales:.2f}")

# exercies 2

transactions = [250, 450, 120, 800, 350, 600, 150]

total_transaction_amount = 0
total_number_of_transactions = 0
high_value_transaction = 0
standard_transaction = 0

for transaction in transactions:
    total_transaction_amount += transaction
    total_number_of_transactions += 1

    if transaction >= 500:
        high_value_transaction += 1
    else:
        standard_transaction += 1

average_transaction_amount = total_transaction_amount / total_number_of_transactions

print("\n CUSTOMER TRANSACTION REPORT")
print(f"Total Transaction Amount:{total_transaction_amount:2f}")
print(f"Total Transactions:{total_number_of_transactions}")
print(f"Average Transaction Amount:{average_transaction_amount:2f}")
print(f"High Value Transaction:{high_value_transaction}")
print(f"Regular Transaction:{standard_transaction}")


# exercie 3

working_hours = [8, 6, 9, 7, 10, 5, 8, 11]

total_working_hours = 0
total_number_of_employees = 0
no_of_employees_who_achieved_target = 0
number_of_employees_who_did_not_achieve_target = 0

for hours in working_hours:
    total_working_hours += hours
    total_number_of_employees += 1

    if hours >= 8:
       no_of_employees_who_achieved_target += 1
    else:
       number_of_employees_who_did_not_achieve_target +=1

average_working_hours = total_working_hours / total_number_of_employees

print("\nEmployee Attendance Report")
print(f"Total Working Hours:{total_working_hours}")
print(f"Total Employees:{total_number_of_employees}")
print(f"Average Working Hours:{average_working_hours:.2f}")
print(f"Target Achieved:{no_of_employees_who_achieved_target}")
print(f"Target Not Achieved:{number_of_employees_who_did_not_achieve_target}")


delivery_days = [2, 5, 3, 7, 1, 4, 6, 3, 2, 8]

total_orders = 0
total_delivery_days = 0 
faster_delivery = 0
delayed_delivery = 0
standard_delivery = 0

for days in delivery_days:
    total_delivery_days += days
    total_orders += 1

    if days <= 2:
        faster_delivery += 1
    elif days <=5:
        standard_delivery += 1
    else:
        delayed_delivery += 1

average_delivery_time = total_delivery_days / total_orders

print("\nDelivery Performance Report")
print(f"Total orders:{total_orders}")
print(f"Total Delivery Days:{total_delivery_days}")
print(f"Average Delivery Time:{average_delivery_time:.2f}days")
print(f"Fast Deliveries:{faster_delivery}")
print(f"Standard Delivery:{standard_delivery}")
print(f"Delayed Delivery:{delayed_delivery}")

# conditional accumulation
transactions = [250, 800, 120, 1500, 450, 600]

high_value_revenue = 0 

for transaction in transactions:
    if transaction >= 500:
        high_value_revenue += transaction

print(f"High Value Revenue:{high_value_revenue:.2f}")


#  Retail Revenue Analysis
purchases = [350, 1200, 750, 2000, 150, 900, 1500, 450]

total_number_of_purchases = 0
total_revenue = 0
number_of_high_value_purchases = 0
number_of_regular_purchases = 0
total_revenue_from_high_value_purchases = 0
total_revenue_from_regular_purchases = 0

for purchase in purchases:
    total_number_of_purchases += 1
    total_revenue += purchase

    if purchase >= 1000:
        total_revenue_from_high_value_purchases += purchase
    else:
        total_revenue_from_regular_purchases += purchase

    if purchase >= 1000:
        
        number_of_high_value_purchases += 1
    else:
        number_of_regular_purchases += 1

average_purchase_amount = total_revenue / total_number_of_purchases
average_amount_of_high_value_purchases = total_revenue_from_high_value_purchases / number_of_high_value_purchases

print("\n Retail Revenue Report")
print(f"Total Purchases:{total_number_of_purchases}")
print(f"Total Revenue:${total_revenue:.2f}")
print(f"Average Purchase Amount:${average_purchase_amount:.2f}")
print(f"High Value Purchases:{number_of_high_value_purchases}")
print(f"Regular Purchases:{number_of_regular_purchases}")
print(f"High Value Revenue:${total_revenue_from_high_value_purchases}")
print(f"Regular Revenue:\u00A3{total_revenue_from_regular_purchases}")
print(f"Average High Value Purchase:{average_amount_of_high_value_purchases:.2f}")

    

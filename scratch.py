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
print(f"Average Delivery Time:{average_delivery_time:2f}days")
print(f"Fast Deliveries:{faster_delivery}")
print(f"Standard Delivery:{standard_delivery}")
print(f"Delayed Delivery:{delayed_delivery}")


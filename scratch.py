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

    




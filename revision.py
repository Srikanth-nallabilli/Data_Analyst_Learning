# Customer Purchase Analysis
customer_name = input("enter customer name:")
total_spending = float(input("enter total spending :"))
total_orders = int(input("enter total orders:"))
membership_status = input("are you a member ? (yes/no):").strip().lower()

# customer classification
if total_spending>= 2000:
    customer_category = "platinum"
elif total_spending>= 1000:
    customer_category = "gold"
elif total_spending>= 500:
    customer_category = "silver"
else:
    customer_category = "bronze"

# discount rules 
if membership_status == "yes" and total_spending>=1000:
    discount_percentage = 15
elif membership_status == "yes" and total_spending< 1000:
    discount_percentage = 5
elif membership_status == "no" and total_spending>=1500:
    discount_percentage = 10
else:
    discount_percentage = 0




#calculations
average_order_value = total_spending / total_orders
discount_amount = (total_spending* discount_percentage)/ 100
final_payable_amount = total_spending- discount_amount

print ("\nCUSTOMER PURCHASE REPORT")
print(f"customer name: {customer_name}")
print(f"Total spending: {total_spending:.2f}")
print(f"Total orders: {total_orders}")
print(f"Average order value:{average_order_value}")
print(f"membership status:{ membership_status}")
print(f"Customer category:{customer_category}")
print(f"Discount percentage:{discount_percentage}%")
print(f"Discount Amount:{discount_amount}")
print(f"final payable amount:{final_payable_amount}")

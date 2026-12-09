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
     delivery_performance = "serverly delayed"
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
print(f"order amount:{order_amount}")
print(f"membership status:{membership_status}")
print(f"quantity order:{quantity_ordered}")

print("\norder analysis")

print(f"order status:{order_status}")
print(f"discount percentage: {discount_percentage}")
print(f"discount amount:{discounted_amount}")
print(f"delivery charge:{delivery_charge}")
print(f"final payable amount:{final_payable_amount}")
print(f"remaining stock:{remaining_stock}")

print("\n delivery analysis")

print(f"expected delivery days:{expected_delivery_days}")
print(f"actual delivery days:{actual_delivery_days}")
print(f"delivery delay:{delivery_delay}")
print(f"delivery status:{delivery_performance}")
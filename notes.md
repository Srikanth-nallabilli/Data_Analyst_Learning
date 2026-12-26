# Python — Personal Technical Notes

## Purpose

My personal reference for Python, starting from fundamentals
and progressing towards Data Analytics, Data Engineering,
Machine Learning and AI.

These notes cover:

- What each concept means.
- Why it is needed.
- How Python processes it internally.
- Syntax and practical examples.
- Real-world business applications.
- Common mistakes and important differences.

---

# DAY 1 — PYTHON FUNDAMENTALS

## 1. Python Basics and print()

### What is Python?

Python is a high-level, general-purpose programming language.

High-level means that code can be written in a relatively
human-readable form without directly managing machine-level
instructions.

Python is commonly used for data analysis, automation,
data engineering, machine learning, AI and application development.

### print()

The print() function displays information in the console.

Syntax:

```python
print(value)
```

Examples:

```python
print("Hello World")
print(100)
print(10 + 20)
```

Output:

```text
Hello World
100
30
```

Text must be enclosed in quotation marks.
Numbers and mathematical expressions do not require quotes.

```python
print("10 + 20")  # 10 + 20
print(10 + 20)    # 30
```

The first statement displays text.
The second statement performs a calculation.

### Comments

Comments describe the purpose of code.
Python ignores comments during execution.

```python
# Calculate the monthly profit
profit = 25000 - 18000
print(profit)
```

### Escape Characters

Escape characters represent special characters inside strings.

| Character | Meaning |
|-----------|---------|
| \n | New line |
| \t | Horizontal tab |
| \\ | Backslash |
| \" | Double quotation mark |
| \' | Single quotation mark |

Example:

```python
print("Customer Report\nRevenue: 5000")
```

Output:

```text
Customer Report
Revenue: 5000
```

### Where print() is useful

- Displaying calculation results.
- Checking intermediate values while debugging.
- Generating basic reports.
- Understanding how a program is executing.

---

## 2. Variables

### What is a variable?

A variable is a name that refers to a value or object.

```python
revenue = 25000
```

Here:

- revenue is the variable name.
- = is the assignment operator.
- 25000 is the assigned value.

Python creates an integer object representing 25000
and associates the name revenue with that object.

The value can then be accessed using the variable name.

```python
revenue = 25000
expenses = 18000
profit = revenue - expenses

print(profit)
```

Output:

```text
7000
```

### Why variables are needed

Without variables, values would have to be written repeatedly.

```python
print(25000 - 18000)
print((25000 - 18000) / 25000 * 100)
```

Using variables:

```python
revenue = 25000
expenses = 18000

profit = revenue - expenses
profit_margin = (profit / revenue) * 100
```

Variables make code reusable, readable and easier to maintain.

### Variable Naming Rules

- Can contain letters, numbers and underscores.
- Cannot start with a number.
- Cannot contain spaces or hyphens.
- Cannot use reserved Python keywords.
- Variable names are case-sensitive.

Valid:

```python
customer_name = "John"
total_sales = 5000
sales2026 = 10000
```

Invalid:

```text
customer name
2026sales
total-sales
if
```

### Case Sensitivity

```python
sales = 1000
Sales = 2000
```

Python treats these as two separate variables.

### Reassignment

A variable can be assigned a different value.

```python
sales = 500
sales = 700

print(sales)
```

Output: 700

The name sales now refers to 700 instead of 500.

### Updating an Existing Value

```python
sales = 500
sales = sales + 200

print(sales)
```

Output: 700

Python evaluates the right-hand side first,
then assigns the result to the variable on the left.

Shorter version:

```python
sales += 200
```

### Professional Naming Convention

Python commonly uses snake_case for variable names.

```python
monthly_revenue = 25000
customer_satisfaction_rating = 4.5
total_number_of_orders = 100
```

Meaningful names explain what the data represents.

Avoid unnecessary names such as a, b and x
when working with business information.

---

## 3. Data Types

### What is a data type?

A data type determines the kind of value being represented
and which operations can be performed on it.

For example, two integers can be added mathematically,
whereas adding two strings joins their text.

```python
print(10 + 20)      # 30
print("10" + "20")  # 1020
```

### Fundamental Data Types

| Type | Description | Example |
|------|-------------|---------|
| int | Whole number | 100 |
| float | Floating-point number | 45.75 |
| str | Text | "London" |
| bool | Boolean value | True |
| NoneType | Absence of a value | None |

### Integer — int

Represents whole numbers, including negative numbers and zero.

```python
total_orders = 100
remaining_stock = 25
temperature = -5
```

### Float — float

Represents floating-point numbers, commonly used for decimals.

```python
revenue = 25000.50
customer_rating = 4.5
profit_margin = 28.75
```

Important:

Floating-point numbers are approximations in binary.
Some decimal calculations may produce small precision differences.

```python
print(0.1 + 0.2)
```

Output:

```text
0.30000000000000004
```

Formatting can control the displayed decimal places.

For financial systems requiring exact decimal arithmetic,
Python's Decimal type is more appropriate.

### String — str

Represents a sequence of characters.

```python
customer_name = "John"
postcode = "BH1 2AA"
customer_id = "00125"
```

Identifiers such as phone numbers, postcodes and customer IDs
are often better represented as strings.

They are identifiers, not numerical measurements.

Example:

```python
customer_id = "00125"
print(int(customer_id))
```

Output: 125

Converting the identifier to an integer removes leading zeros.

### Boolean — bool

Represents one of two values:

```python
True
False
```

Commonly used to represent conditions and decisions.

```python
customer_active = True
payment_completed = False
```

Boolean values are case-sensitive.

```python
True     # Boolean
"True"   # String
```

### None

Represents the absence of a value.

```python
customer_rating = None
```

None is different from:

- 0: a numerical value.
- "": an empty string.
- False: a Boolean value.

A missing customer rating does not necessarily mean
the customer gave a rating of zero.

### Checking Data Types

```python
revenue = 25000
rating = 4.5
name = "John"
active = True

print(type(revenue))
print(type(rating))
print(type(name))
print(type(active))
```

Output:

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

### Dynamic Typing

Python determines the type of an object at runtime.

A variable name can refer to objects of different types.

```python
value = 100
print(type(value))  # int

value = "London"
print(type(value))  # str
```

Although this is allowed, maintaining consistent types
usually makes business code easier to understand.

### Choosing Data Types for Business Data

| Business Field | Suitable Type |
|----------------|---------------|
| Customer name | str |
| Customer ID | str |
| Phone number | str |
| Postcode | str |
| Number of orders | int |
| Available stock | int |
| Customer rating | float |
| Profit margin | float |
| Discount eligibility | bool |
| Missing rating | None |

---

## 4. Strings and String Operations

### What is a string?

A string is an ordered sequence of characters.

```python
word = "PYTHON"
```

Each character has a position called an index.

Strings are immutable, meaning their individual characters
cannot be directly modified after creation.

### Concatenation

Joining strings using the + operator.

```python
first_name = "John"
last_name = "Smith"

full_name = first_name + " " + last_name

print(full_name)
```

Output: John Smith

The space must be explicitly included.

### String Repetition

```python
print("Python " * 3)
```

Output:

```text
Python Python Python
```

### String Length

len() returns the number of characters in a string.

```python
print(len("Python"))  # 6
print(len("John Smith"))  # 10
```

Spaces are also counted as characters.

### Indexing

Indexing retrieves an individual character.

Python indexing starts from zero.

```text
Character:       P   Y   T   H   O   N

Positive index:  0   1   2   3   4   5

Negative index: -6  -5  -4  -3  -2  -1
```

Positive indexing starts from the left.

Negative indexing starts from the right.

```python
word = "PYTHON"

print(word[0])   # P
print(word[2])   # T
print(word[-1])  # N
print(word[-2])  # O
```

Accessing a position that does not exist produces IndexError.

```python
word[10]
```

### Slicing

Slicing extracts a portion of a string.

Syntax:

```python
string[start:stop:step]
```

- start: starting index, included.
- stop: ending index, excluded.
- step: movement between positions.

Default step is 1.

```python
word = "PYTHON"

print(word[0:3])   # PYT
print(word[:3])    # PYT
print(word[3:])    # HON
print(word[:])     # PYTHON
print(word[::2])   # PTO
print(word[::-1])  # NOHTYP
```

Why does word[0:3] return PYT instead of PYTH?

Because index 3 is excluded.

### Extracting the Last Four Digits

```python
account_number = "123456789"

last_four = account_number[-4:]

print(last_four)
```

Output: 6789

Useful for masking account numbers and displaying
only the final digits of sensitive identifiers.

### Important Slicing Mistake

```python
number[-1:-5]
```

This normally returns an empty string because the default
step moves forward, while the specified indexes require
backward movement.

Correct ways:

```python
number[-4:]       # Last four characters
number[-1:-5:-1]  # Last four characters in reverse
```

### String Methods

A method is an operation associated with an object.

Syntax:

```python
object.method()
```

| Method | Purpose |
|--------|---------|
| strip() | Removes surrounding whitespace |
| lower() | Converts text to lowercase |
| upper() | Converts text to uppercase |
| title() | Converts words to title case |
| replace() | Replaces specified text |

Examples:

```python
name = "  John Smith  "

print(name.strip())  # John Smith
print(name.lower())  #   john smith
print(name.upper())  #   JOHN SMITH
```

### Strings Are Immutable

```python
name = "JOHN"

name.lower()

print(name)
```

Output: JOHN

The lower() method returns a new string.
It does not modify the original string.

To retain the result:

```python
name = name.lower()

print(name)
```

Output: john

### Method Chaining

Multiple methods can be applied consecutively.

```python
membership_status = "  YES  "

membership_status = membership_status.strip().lower()

print(membership_status)
```

Output: yes

Execution order:

1. strip() removes surrounding spaces.
2. lower() converts the resulting text to lowercase.
3. The final value is assigned to membership_status.

### Real-World Application: Data Cleaning

Raw customer data may contain inconsistent values.

```text
YES
yes
 Yes
YES
```

Normalising these values prevents incorrect comparisons.

```python
membership_status = input("Membership: ").strip().lower()
```

All these inputs become "yes".

This is a basic form of data cleaning and standardisation.

---

## 5. Type Conversion

### What is type conversion?

Changing a value from one data type to another.

Also known as type casting.

### Why it is needed

Data received from users, CSV files, APIs or other systems
may not be represented in the required data type.

For example:

```python
revenue = "25000"
expenses = "18000"
```

These values are strings.

Mathematical subtraction cannot be performed directly.

```python
revenue = float(revenue)
expenses = float(expenses)

profit = revenue - expenses

print(profit)
```

Output: 7000.0

### Conversion Functions

| Function | Converts To |
|----------|-------------|
| int() | Integer |
| float() | Floating-point number |
| str() | String |
| bool() | Boolean |

### int()

```python
int("500")   # 500
int(75.99)   # 75
int(-4.75)   # -4
```

int() truncates the fractional part towards zero.
It does not round to the nearest integer.

```python
int(9.99)   # 9
int(-9.99)  # -9
```

### Important Conversion Error

```python
int("75.50")
```

Produces ValueError.

Reason:

The string contains a decimal point and is not a valid
integer-formatted string.

Correct approach:

```python
int(float("75.50"))
```

Execution:

```text
"75.50" -> 75.5 -> 75
 string    float   int
```

### float()

```python
float("75.50")  # 75.5
float("100")    # 100.0
float(50)       # 50.0
```

### str()

```python
str(100)    # "100"
str(4.5)    # "4.5"
str(True)   # "True"
```

Useful when numerical values must be combined with text.

```python
age = 25

print("Age: " + str(age))
```

### bool()

Converts a value according to its truthiness.

Falsy values include:

- False
- None
- Numerical zero
- Empty strings
- Empty collections

Most other values are truthy.

| Expression | Result |
|------------|--------|
| bool(0) | False |
| bool(0.0) | False |
| bool(1) | True |
| bool(-5) | True |
| bool("") | False |
| bool(" ") | True |
| bool("0") | True |
| bool("False") | True |
| bool(None) | False |

### Important Boolean Conversion Mistake

```python
bool("False")
```

Output: True

Python does not interpret the meaning of the text.
It checks whether the string is empty.

"False" contains characters, so it is truthy.

To convert a yes/no input into a Boolean:

```python
answer = input("Active customer? ").strip().lower()

active_customer = answer == "yes"
```

If the input is "yes", the result is True.

If the input is "no", the result is False.

Invalid inputs should be validated separately in real applications.

---

## 6. User Input

### What is input()?

input() pauses program execution and accepts text
entered by the user.

```python
customer_name = input("Enter customer name: ")

print(customer_name)
```

### How input() Works

1. Python reaches the input() function.
2. The prompt is displayed in the terminal.
3. Program execution waits.
4. The user enters a value and presses Enter.
5. input() returns the entered text as a string.
6. The returned value is assigned to the variable.
7. Execution continues to the next statement.

### Important Rule

input() always returns a string.

```python
age = input("Enter age: ")

print(type(age))
```

Even if the entered value is 25, the type is str.

### Converting Input

```python
customer_name = input("Enter name: ")

total_orders = int(input("Enter total orders: "))

total_spending = float(input("Enter total spending: "))
```

For int(input()):

- input() receives the text.
- int() converts the text into an integer.
- The resulting integer is assigned to the variable.

Python evaluates the inner function first.

### Hardcoding vs Dynamic Input

Hardcoded value:

```python
salary = 3000
```

Dynamic input:

```python
salary = float(input("Enter salary: "))
```

Hardcoding is useful for fixed examples and testing.

Dynamic input allows the same program to work with
different values without modifying the source code.

### Multiple Inputs

```python
name = input("Customer name: ")
orders = int(input("Total orders: "))
spending = float(input("Total spending: "))
```

Each input() call accepts one line of input.

The terminal asks for each value separately.

### Processing Multiple Customers

A program containing one set of input statements processes
one customer each time it runs.

To process another customer, the program must be run again.

Loops can automate this repetition.

### Common Error

```python
orders = int(input("Enter orders: "))
```

If the user enters "ten", Python raises ValueError.

Input validation and exception handling are needed
to handle invalid values safely.

---

## 7. Arithmetic Operators

Arithmetic operators perform mathematical calculations.

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| + | Addition | 10 + 3 | 13 |
| - | Subtraction | 10 - 3 | 7 |
| * | Multiplication | 10 * 3 | 30 |
| / | Division | 10 / 3 | 3.333... |
| // | Floor division | 10 // 3 | 3 |
| % | Modulus | 10 % 3 | 1 |
| ** | Exponentiation | 10 ** 3 | 1000 |

### Normal Division

```python
print(29 / 6)
```

Output: 4.833333333333333

The / operator returns a floating-point result,
even when the division is exact.

```python
10 / 2  # 5.0
```

### Floor Division

```python
29 // 6  # 4
```

Floor division returns the floor of the quotient.

The floor is the greatest integer less than or equal
to the actual quotient.

### Negative Floor Division

```python
-19 / 4   # -4.75
-19 // 4  # -5
```

Floor division moves towards negative infinity,
not towards zero.

Examples:

```python
38 // 7   # 5
-38 // 7  # -6
-19 // 4  # -5
```

### Difference Between Floor Division and int()

```python
int(-4.75)  # -4
-19 // 4    # -5
```

int() truncates towards zero.

Floor division rounds down towards negative infinity.

They are not interchangeable.

### Modulus

The % operator returns the remainder.

```python
29 % 6  # 5
```

Explanation:

```text
29 = (6 * 4) + 5
```

Relationship between floor division and modulus:

```python
a = 29
b = 6

a == (a // b) * b + (a % b)
```

Result: True

### Practical Application of Floor Division and Modulus

A warehouse has 125 products.
Each box holds 12 products.

```python
products = 125
box_capacity = 12

full_boxes = products // box_capacity
remaining_products = products % box_capacity

print(full_boxes)
print(remaining_products)
```

Output:

```text
10
5
```

10 complete boxes can be filled, with 5 products remaining.

### Even and Odd Numbers

```python
number = 10

is_even = number % 2 == 0
```

If division by 2 leaves no remainder, the number is even.

### Exponentiation

```python
2 ** 3  # 8
5 ** 2  # 25
```

Useful for mathematical calculations, statistics
and machine learning formulas.

### Operator Precedence

Python evaluates operators according to priority.

For basic arithmetic:

1. Parentheses
2. Exponentiation
3. Multiplication, division, floor division and modulus
4. Addition and subtraction

```python
10 + 5 * 2    # 20
(10 + 5) * 2  # 30
```

Operators with the same priority generally evaluate
from left to right, except exponentiation.

```python
2 ** 3 ** 2
```

Evaluated as:

```python
2 ** (3 ** 2)
```

Result: 512

Use parentheses when calculation order needs to be explicit.

### Division by Zero

```python
100 / 0
```

Produces ZeroDivisionError.

Common business scenarios where this can happen:

- Revenue is zero when calculating profit margin.
- Total orders are zero when calculating average order value.
- Total customers are zero when calculating average spending.
- Target is zero when calculating target achievement.

A zero denominator must be handled before division.

---

## 8. F-Strings and Business Calculations

### What is an f-string?

A formatted string literal that allows variables
and expressions to be inserted directly into text.

Syntax:

```python
f"Text {variable}"
```

Example:

```python
customer_name = "John"
revenue = 5000

print(f"Customer: {customer_name}")
print(f"Revenue: {revenue}")
```

Output:

```text
Customer: John
Revenue: 5000
```

The f before the quotation marks tells Python
to evaluate expressions inside curly brackets.

Without f:

```python
print("Revenue: {revenue}")
```

Output:

```text
Revenue: {revenue}
```

### Expressions Inside F-Strings

```python
revenue = 5000
expenses = 3000

print(f"Profit: {revenue - expenses}")
```

Output: Profit: 2000

For reusable business calculations, storing the result
in a variable is generally clearer.

```python
profit = revenue - expenses

print(f"Profit: {profit}")
```

### Decimal Formatting

```python
profit_margin = 28.000000000000004

print(f"Profit margin: {profit_margin:.2f}%")
```

Output:

```text
Profit margin: 28.00%
```

Meaning of .2f:

- .2 specifies two decimal places.
- f specifies fixed-point formatting.

### Formatting Options

| Format | Meaning |
|--------|---------|
| :.1f | One decimal place |
| :.2f | Two decimal places |
| :.3f | Three decimal places |
| :, | Thousands separator |
| :,.2f | Thousands separator and two decimals |
| :.2% | Percentage formatting with two decimals |

Examples:

```python
revenue = 25000

print(f"Revenue: £{revenue:,.2f}")
```

Output:

```text
Revenue: £25,000.00
```

Percentage formatting:

```python
margin = 0.28

print(f"{margin:.2%}")
```

Output: 28.00%

Important:

If a value has already been multiplied by 100,
use normal decimal formatting followed by %.

```python
margin = 28

print(f"{margin:.2f}%")
```

Formatting changes the displayed representation,
not the original stored value.

### Business Metric Reference

#### Profit

The amount remaining after expenses are deducted from revenue.

```python
profit = revenue - expenses
```

Example:

```text
Revenue = £25,000
Expenses = £18,000
Profit = £7,000
```

#### Profit Margin

The percentage of revenue remaining as profit.

```python
profit_margin = (profit / revenue) * 100
```

Example:

```text
Profit = £7,000
Revenue = £25,000
Profit margin = 28%
```

Profit and profit margin are different.

Profit measures the monetary amount earned.
Profit margin measures profitability relative to revenue.

#### Average Order Value

Average revenue generated per order.

```python
average_order_value = total_revenue / total_orders
```

#### Average Customer Spending

Average revenue generated per customer.

```python
average_customer_spending = revenue / total_customers
```

Orders and customers are different denominators.

One customer may place multiple orders.

#### Return Percentage

Percentage of orders that were returned.

```python
return_percentage = (returned_orders / total_orders) * 100
```

#### Target Achievement

Actual performance as a percentage of the target.

```python
target_achievement = (actual / target) * 100
```

Example:

```text
Actual revenue = £25,000
Revenue target = £20,000
Target achievement = 125%
```

125% means the target was exceeded by 25%.

#### Attendance Percentage

```python
attendance_percentage = (days_attended / required_days) * 100
```

#### Total Earnings

```python
total_earnings = salary + bonus
```

#### Discount Amount

The monetary value deducted from the original price.

```python
discount_amount = order_amount * discount_percentage / 100
```

#### Discounted Amount

The price remaining after the discount is deducted.

```python
discounted_amount = order_amount - discount_amount
```

#### Final Payable Amount

```python
final_payable_amount = discounted_amount + delivery_charge
```

Example:

```text
Original order amount = £150
Discount percentage = 10%
Discount amount = £15
Discounted amount = £135
Delivery charge = £5
Final payable amount = £140
```

### Integrated Business Example

```python
store_name = input("Enter store name: ")
revenue = float(input("Enter revenue: "))
expenses = float(input("Enter expenses: "))

profit = revenue - expenses

# Assumes revenue is not zero.
profit_margin = (profit / revenue) * 100

print("\nSTORE PERFORMANCE REPORT")
print(f"Store: {store_name}")
print(f"Revenue: £{revenue:,.2f}")
print(f"Expenses: £{expenses:,.2f}")
print(f"Profit: £{profit:,.2f}")
print(f"Profit margin: {profit_margin:.2f}%")
```

This combines variables, data types, user input,
type conversion, arithmetic and formatted reporting.

---

# DAY 2 — DECISION MAKING IN PYTHON

## 9. Comparison Operators

### What are comparison operators?

Operators that compare two values.

The result of a basic comparison is a Boolean value:
True or False.

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| == | Equal to | 10 == 10 | True |
| != | Not equal to | 10 != 5 | True |
| > | Greater than | 10 > 5 | True |
| < | Less than | 10 < 5 | False |
| >= | Greater than or equal to | 10 >= 10 | True |
| <= | Less than or equal to | 10 <= 5 | False |

### Assignment vs Comparison

```python
sales = 500
```

Assigns 500 to the variable sales.

```python
sales == 500
```

Checks whether sales is equal to 500.

The = operator assigns a value.
The == operator compares values.

### Why Comparison Operators Are Needed

Business decisions depend on comparing actual values
against thresholds, targets and requirements.

Examples:

- Is revenue above the target?
- Is enough stock available?
- Is the customer eligible for a discount?
- Has the employee met the performance requirements?
- Does a transaction exceed a risk threshold?

### Translating Business Requirements

| Business Wording | Operator |
|------------------|----------|
| At least | >= |
| Minimum | >= |
| No less than | >= |
| Greater than | > |
| More than | > |
| Above | > |
| At most | <= |
| Maximum | <= |
| No more than | <= |
| Below | < |
| Less than | < |
| Exactly | == |
| Different from | != |

### Importance of Equality at Thresholds

```python
available_stock = 20
quantity_ordered = 20

order_available = available_stock >= quantity_ordered
```

Result: True

Using > instead of >= would reject the order
even though sufficient stock is available.

Equality matters whenever the business requirement
includes the threshold itself.

### Comparing Negative Numbers

```python
-5 > -10   # True
-10 > -5   # False
-3 < -1    # True
```

Number line:

```text
-10 ---- -5 ---- 0 ---- 5 ---- 10
```

Numbers further to the right are greater.

Among negative numbers, the number closer to zero is greater.

### Comparing Strings

Strings are compared lexicographically,
character by character using Unicode code points.

```python
"apple" < "banana"  # True
"10" > "2"          # False
```

Why is "10" > "2" False?

Python compares the first character of each string.

"1" comes before "2", so "10" is considered smaller.

Python does not automatically interpret numeric strings
as numerical values.

Correct numerical comparison:

```python
int("10") > int("2")
```

Result: True

### Chained Comparisons

Python supports multiple comparisons in one expression.

```python
rating = 4.5

valid_rating = 0 <= rating <= 5
```

Equivalent to:

```python
valid_rating = rating >= 0 and rating <= 5
```

Useful for checking whether values fall within valid ranges.

### Storing Comparison Results

```python
revenue = 25000
target = 20000

target_achieved = revenue >= target

print(target_achieved)
```

Output: True

The variable target_achieved stores a Boolean value,
which can be reused in later conditions.

### Business Example: Employee Performance

```python
tasks_completed = 48
target_tasks = 50

days_attended = 22
required_days = 22

performance_rating = 4.5
minimum_rating = 4.0

task_target_met = tasks_completed >= target_tasks

attendance_target_met = days_attended == required_days

rating_above_minimum = performance_rating > minimum_rating

below_task_target = tasks_completed < target_tasks
```

Results:

```text
Task target met: False
Attendance target met: True
Rating above minimum: True
Below task target: True
```

---

## 10. Logical Operators

### What are logical operators?

Logical operators combine conditions or reverse
their truth values.

| Operator | Meaning |
|----------|---------|
| and | Both conditions must be truthy |
| or | At least one condition must be truthy |
| not | Reverses the truth value |

### Why Logical Operators Are Needed

A business decision often depends on multiple requirements.

For example, loan eligibility may depend on both salary
and credit score.

A single comparison cannot represent both requirements.

### Truth Table

| A | B | A and B | A or B |
|---|---|---------|--------|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

### and

Used when every requirement must be satisfied.

Business rule:

- Salary must be at least £2,500.
- Credit score must be at least 700.

```python
salary = 3000
credit_score = 750

loan_eligible = salary >= 2500 and credit_score >= 700
```

Evaluation:

```text
3000 >= 2500 -> True
750 >= 700   -> True

True and True -> True
```

If either condition is False, eligibility becomes False.

### or

Used when satisfying at least one requirement is sufficient.

Business rule:

- Total spending must be at least £1,000.
- OR total orders must exceed 10.

```python
total_spending = 750
total_orders = 12

discount_eligible = total_spending >= 1000 or total_orders > 10
```

Evaluation:

```text
750 >= 1000 -> False
12 > 10     -> True

False or True -> True
```

Both conditions can also be True.
The or operator is inclusive, not exclusive.

### not

Reverses the truth value.

```python
not True   # False
not False  # True
```

Business example:

```python
days_since_last_purchase = 45

inactive_customer = days_since_last_purchase > 30

active_customer = not inactive_customer
```

Results:

```text
Inactive customer: True
Active customer: False
```

### Logical Operator Precedence

Order of evaluation:

1. Parentheses
2. Comparisons
3. not
4. and
5. or

Example:

```python
True or False and False
```

Python evaluates and first:

```text
True or (False and False)
True or False
True
```

Changing the parentheses changes the result.

```python
(True or False) and False
```

Result: False

### Combining Multiple Conditions

```python
premium_customer = True
customer_rating = 3.5
active_customer = True

valuable_customer = premium_customer and (
    customer_rating >= 4 or active_customer
)
```

The customer must be premium and must satisfy
at least one of the conditions inside the parentheses.

Parentheses make the intended business logic explicit.

### Short-Circuit Evaluation

Python does not always evaluate every condition.

For and:

If the first operand is falsy, Python does not evaluate
the second operand because the result cannot be truthy.

For or:

If the first operand is truthy, Python does not evaluate
the second operand.

Practical example:

```python
total_orders = 0
revenue = 500

result = total_orders > 0 and revenue / total_orders > 50
```

The first condition is False.

Python skips the division, preventing ZeroDivisionError.

The order of conditions matters in this example.

### Important Technical Detail

and and or do not always return Boolean values.

They can return one of their operands.

```python
print(0 or 100)      # 100
print("John" and 5)  # 5
```

When used with comparison expressions,
the operands are usually Boolean values.

The not operator always returns a Boolean.

### Common Logical Error

Incorrect:

```python
rating == 4 or 5
```

Python interprets this as:

```python
(rating == 4) or 5
```

The value 5 is truthy, so this does not correctly check
whether the rating is either 4 or 5.

Correct:

```python
rating == 4 or rating == 5
```

### Business Example: Customer Risk Analysis

```python
customer_name = input("Enter customer name: ")
total_spending = float(input("Enter spending: "))
total_orders = int(input("Enter total orders: "))
returned_orders = int(input("Enter returned orders: "))
days_since_last_purchase = int(input("Days since purchase: "))
customer_rating = float(input("Enter rating: "))

# Assumes total_orders is greater than zero.

average_order_value = total_spending / total_orders

return_percentage = (returned_orders / total_orders) * 100

premium_customer = (
    average_order_value > 500 and total_orders > 10
)

discount_eligible = (
    total_spending >= 1000 or total_orders > 10
)

inactive_customer = days_since_last_purchase > 30

active_customer = not inactive_customer

high_return_risk = (
    return_percentage > 10 and total_orders > 5
)

valuable_customer = (
    premium_customer and customer_rating >= 4.0
)

print("\nCUSTOMER PERFORMANCE REPORT")
print(f"Customer: {customer_name}")
print(f"Average order value: £{average_order_value:.2f}")
print(f"Return percentage: {return_percentage:.2f}%")
print(f"Premium customer: {premium_customer}")
print(f"Discount eligible: {discount_eligible}")
print(f"Inactive customer: {inactive_customer}")
print(f"Active customer: {active_customer}")
print(f"High return risk: {high_return_risk}")
print(f"Valuable customer: {valuable_customer}")
```

### Real-World Applications

- Customer segmentation.
- Transaction monitoring.
- Fraud detection rules.
- Loan eligibility.
- Employee performance assessment.
- Marketing campaign eligibility.
- Data validation and filtering.

---

## 11. Conditional Statements

### What are conditional statements?

Conditional statements control which blocks of code
are executed based on conditions.

Without conditional statements, Python normally executes
statements sequentially from top to bottom.

Conditional statements allow the program to make decisions
and execute different actions.

### Comparison vs Conditional Statement

A comparison produces a result.

```python
sales >= 5000
```

A conditional statement performs an action
based on that result.

```python
if sales >= 5000:
    print("Target achieved")
```

### Conditional Keywords

| Keyword | Purpose |
|---------|---------|
| if | Checks the initial condition |
| elif | Checks an alternative condition |
| else | Executes when previous conditions are false |

### if Statement

```python
profit = 1500

if profit > 1000:
    print("High profit")
```

If the condition is True, the indented block executes.

If the condition is False, the block is skipped.

### if-else Statement

```python
sales = 4000

if sales >= 5000:
    print("Target achieved")
else:
    print("Target not achieved")
```

Output:

```text
Target not achieved
```

Exactly one of these two blocks executes.

### if-elif-else Statement

Used when multiple alternative outcomes are possible.

```python
spending = 750

if spending >= 1000:
    category = "Platinum"
elif spending >= 500:
    category = "Gold"
elif spending >= 200:
    category = "Silver"
else:
    category = "Bronze"

print(category)
```

Output: Gold

### How Python Evaluates an if-elif-else Chain

For spending = 750:

```text
750 >= 1000 -> False
750 >= 500  -> True

Assign "Gold".

Remaining conditions are skipped.
```

Only the first matching block executes.

The else block executes only when no preceding
condition in the chain is truthy.

### Importance of Condition Ordering

Incorrect:

```python
spending = 1500

if spending >= 200:
    print("Silver")
elif spending >= 500:
    print("Gold")
elif spending >= 1000:
    print("Platinum")
```

Output: Silver

Although spending qualifies for Platinum,
the first condition is already True.

Python stops checking the remaining conditions.

Correct:

```python
if spending >= 1000:
    print("Platinum")
elif spending >= 500:
    print("Gold")
elif spending >= 200:
    print("Silver")
else:
    print("Bronze")
```

When minimum thresholds overlap, check the highest
threshold first.

When maximum thresholds overlap, checking the lowest
threshold first may be appropriate.

### Multiple if Statements vs elif

Independent if statements:

```python
x = 50

if x >= 10:
    print("A")

if x >= 40:
    print("B")
```

Output:

```text
A
B
```

Both conditions are evaluated independently.

Using elif:

```python
x = 50

if x >= 10:
    print("A")
elif x >= 40:
    print("B")
```

Output:

```text
A
```

The second condition is skipped because the first is True.

### When to Use Each Approach

Independent if statements:

When multiple classifications or actions can apply
to the same record.

Example:

A customer can be both premium and high-risk.

if-elif-else:

When only one category should be selected.

Example:

A customer should belong to exactly one spending tier.

### Indentation

Python uses indentation to identify blocks of code.

The standard convention is four spaces per indentation level.

```python
if sales >= 5000:
    print("Target achieved")
    print("Eligible for review")

print("Report completed")
```

The first two print statements belong to the if block.

The final print statement is outside the block
and executes regardless of the condition.

### Syntax Rules

- if, elif and else headers require a colon.
- The statements inside a block must be indented.
- elif requires a condition.
- else does not take a condition.
- Parentheses around simple conditions are optional.

### Storing Results Instead of Printing Immediately

Less reusable approach:

```python
if profit > 0:
    print("Profitable")
else:
    print("Not profitable")
```

More reusable approach:

```python
if profit > 0:
    profitability = "Profitable"
elif profit == 0:
    profitability = "Break-even"
else:
    profitability = "Loss-making"

print(f"Profitability: {profitability}")
```

Storing the classification makes it possible to:

- Reuse the result in later conditions.
- Include it in a final report.
- Save it into a dataset.
- Separate calculation logic from presentation.

### Practical Example: Store Performance Analysis

```python
store_name = input("Enter store name: ")
monthly_revenue = float(input("Enter monthly revenue: "))
monthly_expenses = float(input("Enter monthly expenses: "))
revenue_target = float(input("Enter revenue target: "))
total_customers = int(input("Enter total customers: "))
customer_rating = float(input("Enter customer rating: "))

# Calculations
# Assumes revenue, target and customer count are positive.

monthly_profit = monthly_revenue - monthly_expenses

profit_margin = (monthly_profit / monthly_revenue) * 100

target_achievement = (monthly_revenue / revenue_target) * 100

average_customer_spending = monthly_revenue / total_customers

# Revenue performance classification

if target_achievement >= 120:
    performance = "Outstanding performance"
elif target_achievement >= 100:
    performance = "Target achieved"
elif target_achievement >= 80:
    performance = "Needs improvement"
else:
    performance = "Poor performance"

# Profitability classification

if monthly_profit > 0:
    profitability = "Profitable"
elif monthly_profit == 0:
    profitability = "Break-even"
else:
    profitability = "Loss-making"

# Customer satisfaction classification

if customer_rating >= 4.5:
    satisfaction = "Excellent"
elif customer_rating >= 4.0:
    satisfaction = "Good"
elif customer_rating >= 3.0:
    satisfaction = "Average"
else:
    satisfaction = "Poor"

# Bonus eligibility

if (
    target_achievement >= 100
    and profit_margin >= 20
    and customer_rating >= 4.0
):
    bonus_status = "Bonus eligible"
else:
    bonus_status = "Bonus rejected"

# Final report

print("\nSTORE PERFORMANCE REPORT")
print(f"Store: {store_name}")
print(f"Revenue: £{monthly_revenue:,.2f}")
print(f"Expenses: £{monthly_expenses:,.2f}")
print(f"Profit: £{monthly_profit:,.2f}")
print(f"Profit margin: {profit_margin:.2f}%")
print(f"Target achievement: {target_achievement:.2f}%")
print(f"Average spending: £{average_customer_spending:.2f}")

print("\nSTORE ANALYSIS")
print(f"Performance: {performance}")
print(f"Profitability: {profitability}")
print(f"Customer satisfaction: {satisfaction}")
print(f"Bonus status: {bonus_status}")
```

### Sample Test Data

| Input | Value |
|-------|-------|
| Store name | Bournemouth |
| Monthly revenue | 25000 |
| Monthly expenses | 18000 |
| Revenue target | 20000 |
| Total customers | 500 |
| Customer rating | 4.5 |

Expected results:

```text
Monthly profit: £7,000.00
Profit margin: 28.00%
Target achievement: 125.00%
Average spending: £50.00

Performance: Outstanding performance
Profitability: Profitable
Customer satisfaction: Excellent
Bonus status: Bonus eligible
```

---

## 12. Nested Conditional Statements

### What is a nested conditional statement?

An if statement placed inside another conditional block.

Nested conditions represent dependent decisions.

The inner condition is evaluated only if execution
reaches the block containing it.

### Why Nested Conditions Are Needed

Some business processes require decisions to be made
in a particular order.

Example: Employee promotion.

1. Check whether the employee has sufficient experience.
2. If sufficient, check performance rating.
3. If performance is satisfactory, check attendance.
4. Approve the promotion if all requirements are met.

If a requirement fails, the process can stop and provide
the relevant rejection reason.

### Basic Syntax

```python
if condition1:
    if condition2:
        print("Both conditions satisfied")
    else:
        print("Condition 2 failed")
else:
    print("Condition 1 failed")
```

### Indentation Levels

```python
if condition1:             # Level 0
    if condition2:         # Level 1
        if condition3:     # Level 2
            print("Yes")   # Level 3
```

| Level | Indentation |
|-------|-------------|
| Level 0 | 0 spaces |
| Level 1 | 4 spaces |
| Level 2 | 8 spaces |
| Level 3 | 12 spaces |

Each else belongs to the corresponding if
at the same indentation level.

### Execution Flow

```text
Check condition 1
    |
    |-- False -> Reject
    |
    |-- True
          |
          Check condition 2
              |
              |-- False -> Reject
              |
              |-- True
                    |
                    Check condition 3
                        |
                        |-- False -> Reject
                        |
                        |-- True -> Approve
```

### Nested Conditions vs Logical Operators

Using and:

```python
if sales >= 6000 and attendance >= 90:
    print("Approved")
else:
    print("Rejected")
```

Using nested conditions:

```python
if sales >= 6000:
    if attendance >= 90:
        print("Approved")
    else:
        print("Rejected - Low attendance")
else:
    print("Rejected - Low sales")
```

Both approaches can produce the same approval decision.

The nested version provides a specific rejection reason.

However, nested conditions are not the only way to do this.

A flat if-elif-else structure can also provide
specific rejection reasons.

```python
if sales < 6000:
    print("Rejected - Low sales")
elif attendance < 90:
    print("Rejected - Low attendance")
else:
    print("Approved")
```

Use the structure that expresses the business logic
most clearly.

Avoid unnecessary nesting because excessive indentation
can make programs difficult to maintain.

### Practical Example: Employee Promotion

```python
years_of_experience = int(input("Years of experience: "))
performance_rating = float(input("Performance rating: "))
attendance_percentage = float(input("Attendance percentage: "))

if years_of_experience >= 2:
    if performance_rating >= 4:
        if attendance_percentage >= 90:
            print("Promotion approved")
        else:
            print("Rejected - Low attendance")
    else:
        print("Rejected - Low performance")
else:
    print("Rejected - Insufficient experience")
```

### Test Cases

| Experience | Rating | Attendance | Result |
|------------|--------|------------|--------|
| 3 | 4.5 | 95 | Approved |
| 3 | 4.5 | 85 | Low attendance |
| 3 | 3.5 | 95 | Low performance |
| 1 | 4.5 | 95 | Insufficient experience |
| 2 | 4.0 | 90 | Approved |

The last test checks whether exact minimum thresholds
are accepted correctly.

### Practical Example: E-Commerce Order Analysis

Business requirements:

Order confirmation:

- Available stock must be sufficient.
- Confirmed orders of at least £100 are high-value orders.
- Other confirmed orders are standard orders.
- Insufficient stock results in rejection.

Discount:

- Members spending at least £100 receive 15%.
- Other members receive 5%.
- Non-members spending at least £200 receive 10%.
- Other non-members receive no discount.

Delivery charge:

- Members receive free delivery.
- Non-members spending at least £50 receive free delivery.
- Other non-members pay £5.

Delivery performance:

- More than 3 days late: severely delayed.
- 1 to 3 days late: delayed.
- Zero days late: on time.
- Negative delay: early delivery.

```python
# Inputs

customer_name = input("Customer name: ")
order_amount = float(input("Order amount: "))

membership_status = input(
    "Membership status (yes/no): "
).strip().lower()

available_stock = int(input("Available stock: "))
quantity_ordered = int(input("Quantity ordered: "))
expected_delivery_days = int(input("Expected delivery days: "))
actual_delivery_days = int(input("Actual delivery days: "))

# Assumes valid membership status and non-negative amounts,
# positive order quantity and valid delivery information.

# Order confirmation

if available_stock >= quantity_ordered:
    if order_amount >= 100:
        order_status = "High-value order confirmed"
    else:
        order_status = "Standard order confirmed"
else:
    order_status = "Order rejected - Insufficient stock"

# Discount eligibility

if membership_status == "yes":
    if order_amount >= 100:
        discount_percentage = 15
    else:
        discount_percentage = 5
else:
    if order_amount >= 200:
        discount_percentage = 10
    else:
        discount_percentage = 0

# Delivery charge

if membership_status == "yes":
    delivery_charge = 0
else:
    if order_amount >= 50:
        delivery_charge = 0
    else:
        delivery_charge = 5

# Delivery performance

delivery_delay = actual_delivery_days - expected_delivery_days

if delivery_delay > 0:
    if delivery_delay > 3:
        delivery_performance = "Severely delayed"
    else:
        delivery_performance = "Delayed"
else:
    if delivery_delay == 0:
        delivery_performance = "On time"
    else:
        delivery_performance = "Early delivery"

# Financial calculations

discount_amount = order_amount * discount_percentage / 100

discounted_amount = order_amount - discount_amount

if available_stock >= quantity_ordered:
    final_payable_amount = discounted_amount + delivery_charge
    remaining_stock = available_stock - quantity_ordered
else:
    final_payable_amount = 0
    remaining_stock = available_stock

    # No discount or delivery charge is applied to a rejected order.
    discount_percentage = 0
    discount_amount = 0
    discounted_amount = 0
    delivery_charge = 0
    delivery_performance = "Not applicable"

# Final report

print("\nORDER PERFORMANCE REPORT")
print(f"Customer: {customer_name}")
print(f"Order amount: £{order_amount:.2f}")
print(f"Membership: {membership_status}")
print(f"Quantity ordered: {quantity_ordered}")

print("\nORDER ANALYSIS")
print(f"Order status: {order_status}")
print(f"Discount percentage: {discount_percentage}%")
print(f"Discount amount: £{discount_amount:.2f}")
print(f"Discounted amount: £{discounted_amount:.2f}")
print(f"Delivery charge: £{delivery_charge:.2f}")
print(f"Final payable amount: £{final_payable_amount:.2f}")
print(f"Remaining stock: {remaining_stock}")

print("\nDELIVERY ANALYSIS")

if available_stock >= quantity_ordered:
    print(f"Expected delivery days: {expected_delivery_days}")
    print(f"Actual delivery days: {actual_delivery_days}")
    print(f"Delivery delay: {delivery_delay}")

print(f"Delivery status: {delivery_performance}")
```

### Important Business Logic

#### Stock Availability

```python
available_stock >= quantity_ordered
```

Equality must be accepted because an order can consume
all remaining stock.

Example:

```text
Available stock = 20
Quantity ordered = 20
Remaining stock = 0
Order confirmed
```

If available stock is insufficient:

```text
Available stock = 5
Quantity ordered = 8
Remaining stock = 5
Final payable amount = 0
Order rejected
```

Stock must not be deducted for rejected orders.

#### Discount Amount vs Discounted Amount

```python
order_amount = 150
discount_percentage = 10

discount_amount = order_amount * discount_percentage / 100

discounted_amount = order_amount - discount_amount
```

Results:

```text
Discount amount = £15
Discounted amount = £135
```

The discount amount represents the saving.

The discounted amount represents the remaining price.

#### Delivery Delay

```python
delivery_delay = actual_delivery_days - expected_delivery_days
```

| Expected | Actual | Delay | Classification |
|----------|--------|-------|----------------|
| 3 | 2 | -1 | Early delivery |
| 3 | 3 | 0 | On time |
| 3 | 4 | 1 | Delayed |
| 3 | 6 | 3 | Delayed |
| 3 | 7 | 4 | Severely delayed |

The sign of the result determines whether delivery
was early or late.

A rejected order should not have a delivery classification
because the order was not fulfilled.

---

# PROFESSIONAL CODING AND PROBLEM-SOLVING NOTES

## 1. Translating Business Requirements into Code

A business problem should be understood before coding.

Example requirement:

A customer qualifies for a premium membership if
total spending is at least £5,000 and total orders
are greater than 10.

Breakdown:

```text
Required inputs:
    total_spending
    total_orders

Conditions:
    total_spending >= 5000
    total_orders > 10

Relationship:
    Both conditions must be satisfied.

Expected result:
    Premium eligibility
```

Implementation:

```python
premium_eligible = (
    total_spending >= 5000 and total_orders > 10
)
```

This approach separates understanding the requirement
from implementing the syntax.

---

## 2. Standard Program Structure

A typical analytical program can be divided into:

```text
Business requirements
        |
        v
Input collection
        |
        v
Data cleaning and validation
        |
        v
Calculations
        |
        v
Business rules and classifications
        |
        v
Output or report
        |
        v
Testing and debugging
```

### Input Collection

Collect required values and assign appropriate data types.

### Data Cleaning

Standardise inconsistent values.

```python
membership_status = membership_status.strip().lower()
```

### Data Validation

Check whether values are acceptable before using them.

```python
if customer_rating < 0 or customer_rating > 5:
    print("Invalid rating")
```

### Calculations

Generate business metrics.

```python
profit = revenue - expenses
```

### Business Rules

Apply comparisons and conditional statements.

```python
if profit > 0:
    profitability = "Profitable"
```

### Output

Present the results in a readable format.

```python
print(f"Profit: £{profit:,.2f}")
```

### Testing

Verify that the output matches the expected business result.

---

## 3. Boundary Testing

Boundary testing checks values immediately below,
exactly at and immediately above a threshold.

Example:

```python
if order_amount >= 100:
    print("Eligible")
else:
    print("Not eligible")
```

| Test Value | Expected Result |
|------------|-----------------|
| 99 | Not eligible |
| 100 | Eligible |
| 101 | Eligible |

Testing only £150 would not identify an incorrect
use of > instead of >=.

### Types of Test Cases

Normal case:

Typical valid input.

Boundary case:

Input exactly at or close to a business threshold.

Negative case:

Input that should fail a business requirement.

Invalid case:

Input that should not be accepted.

Edge case:

Unusual input that may expose unexpected behaviour.

Examples:

- Zero orders.
- Zero revenue.
- Negative stock.
- Missing customer information.
- Rating above 5.
- Empty customer name.
- Order quantity equal to available stock.

---

## 4. Python Errors and Debugging

### SyntaxError

The code does not follow valid Python syntax.

```python
if sales >= 5000
    print("Success")
```

Reason: Missing colon.

### IndentationError

The code block is incorrectly indented.

```python
if sales >= 5000:
print("Success")
```

### ValueError

The data type is acceptable for an operation,
but the value itself is invalid.

```python
int("75.50")
```

### TypeError

An operation is applied to incompatible types.

```python
"100" + 50
```

### NameError

A variable or name has not been defined.

```python
revenue = 5000

print(revene)
```

Reason: Misspelled variable name.

### ZeroDivisionError

A calculation attempts to divide by zero.

```python
100 / 0
```

### IndexError

A sequence position does not exist.

```python
word = "ABC"

print(word[5])
```

### Logical Error

The code runs successfully but produces an incorrect result.

Business requirement:

Customer is premium when total spending is at least £500.

Incorrect:

```python
premium_customer = average_order_value >= 500
```

Correct:

```python
premium_customer = total_spending >= 500
```

The original code uses the wrong business metric.

Logical errors are particularly dangerous in analytics
because a report may appear valid while containing
incorrect results.

### Debugging Approach

1. Read the error message.
2. Identify the file and line number.
3. Check variable names and data types.
4. Check intermediate calculation results.
5. Compare actual output against expected output.
6. Check operators and threshold values.
7. Correct the problem.
8. Run the program again with multiple test cases.

Example:

```python
print(f"DEBUG - Revenue: {revenue}")
print(f"DEBUG - Expenses: {expenses}")
print(f"DEBUG - Profit: {profit}")
```

Intermediate print statements help identify where
a calculation or classification becomes incorrect.

---

# PERSONAL MISTAKE REFERENCE

## Type Conversion

```python
int("75.50")  # ValueError
```

Correct:

```python
int(float("75.50"))
```

## Boolean Conversion

```python
bool("False")  # True
bool("0")      # True
```

Non-empty strings are truthy.

## Floor Division

```python
29 // 6   # 4
-19 // 4  # -5
```

Floor division rounds towards negative infinity.

## Floor Division vs Integer Conversion

```python
int(-4.75)  # -4
-19 // 4    # -5
```

## Numeric Strings

```python
"10" > "2"  # False
10 > 2      # True
```

Convert numeric strings before numerical comparisons.

## Assignment vs Comparison

```python
=   # Assignment
==  # Comparison
```

## Business Thresholds

```python
>=  # At least
>   # More than
<=  # At most
<   # Below
```

Check whether the threshold itself should be accepted.

## Logical Operators

```python
and  # All requirements
or   # At least one requirement
not  # Reverse truth value
```

## Condition Ordering

For overlapping minimum thresholds,
check the highest threshold first.

## Discount Calculations

```python
discount_amount = original_amount * discount_percentage / 100

discounted_amount = original_amount - discount_amount
```

Discount amount is the saving.
Discounted amount is the remaining price.

## Floating-Point Display

```python
print(f"{profit_margin:.2f}%")
```

Formats the displayed result to two decimal places.

## Conditional Classifications

Store results in variables when they need to be reused
or included in a final report.

## Testing

A successful program execution does not prove
that the business logic is correct.

Always compare the actual output with the expected output.

---

# DEVELOPMENT ENVIRONMENT — VS CODE

## Project Structure

```text
Data_Analyst_Learning/
|
|-- day1.py
|-- day2.py
|-- scratch.py
|-- notes.md
```

### day1.py

Completed Day 1 Python fundamentals and exercises.

### day2.py

Completed Day 2 decision-making exercises.

### scratch.py

Temporary workspace for testing individual concepts,
debugging and practising new exercises.

### notes.md

Permanent technical reference and revision notes.

Markdown files contain formatted documentation.
They are not executable Python programs.

## Running Python

Python code is written in the editor.

PowerShell commands are entered in the terminal.

Run a Python file:

```powershell
python day1.py
```

Run the temporary practice file:

```powershell
python scratch.py
```

### Why Previous Exercises Run Again

Python executes a script from top to bottom.

If day2.py contains multiple exercises with input()
statements, every reachable input statement will execute.

This is why running day2.py may ask for information
from previous exercises before reaching the latest exercise.

Using scratch.py allows one exercise to be tested
without executing the entire daily file.

Completed code should be copied into the appropriate
daily file before replacing the contents of scratch.py.

## Useful Shortcuts

| Shortcut | Purpose |
|----------|---------|
| Ctrl + S | Save file |
| Ctrl + C | Stop running terminal process |
| Ctrl + / | Toggle comments |
| Ctrl + Z | Undo |
| Ctrl + F | Find text |
| Ctrl + Shift + V | Preview Markdown |
| Tab | Increase indentation |
| Shift + Tab | Reduce indentation |

PowerShell command to clear the terminal:

```powershell
cls
```

---

# GIT AND GITHUB

## Git

A version control system that tracks changes to files.

Git maintains a history of committed project changes.

It allows previous versions to be inspected and restored.

## GitHub

An online platform for hosting Git repositories,
sharing projects and collaborating with other developers.

Git and GitHub are different.

Git can work locally without GitHub.

GitHub provides remote repository hosting.

## Important Terminology

| Term | Meaning |
|------|---------|
| Repository | Project tracked by Git |
| Working directory | Current local project files |
| Staging area | Changes selected for the next commit |
| Commit | Recorded snapshot of staged changes |
| Push | Upload local commits to a remote repository |
| Fetch | Download remote repository information |
| Pull | Fetch and integrate remote changes |
| Branch | Separate line of development |
| main | Common default branch name |
| origin | Conventional remote repository name |

## Git Workflow

```text
Write or modify code in VS Code
              |
              v
         Save files
              |
              v
       Working directory
              |
           git add
              |
              v
         Staging area
              |
          git commit
              |
              v
       Local repository
              |
           git push
              |
              v
       GitHub repository
```

## Daily Commands

Check modified and untracked files:

```bash
git status
```

Select files for the next commit:

```bash
git add day2.py notes.md
```

Create a commit:

```bash
git commit -m "Completed Day 2 Python exercises and notes"
```

Upload local commits to GitHub:

```bash
git push
```

## GitHub Desktop Workflow

1. Save completed files in VS Code.
2. Open GitHub Desktop.
3. Select Data_Analyst_Learning.
4. Review changed files.
5. Select the files to include.
6. Enter a meaningful commit summary.
7. Click Commit to main.
8. Click Push origin.

## GitHub Contribution Graph

The contribution graph represents qualifying GitHub activity.

Writing and saving Python code in VS Code does not
automatically create a GitHub contribution.

A qualifying commit must be created and made available
to GitHub.

GitHub generally uses the commit author date
for commit contributions.

If Day 1 and Day 2 files are committed together on one day,
they do not automatically produce contributions
on two separate days.

## Git Author Configuration

Check the configured author name:

```bash
git config user.name
```

Check the configured author email:

```bash
git config user.email
```

Check the author of the latest commit:

```bash
git log -1 --format="%an <%ae>"
```

The commit author email must be associated with the
appropriate GitHub account for contribution attribution.

Git author configuration and GitHub login authentication
are separate settings.

## Common Git Error

```text
fatal: not a git repository
```

Meaning:

The current directory is not inside a Git repository.

Possible reasons:

- Terminal is opened in the wrong folder.
- Git has not been initialised in the project.
- The repository was created in a different location.

Check the current folder before creating another repository.

---

# END OF DAY 2
# Revision — 26 December 2026

## Type conversion

- int("45.75") raises ValueError because
  the string contains a decimal point.
- int(float("45.75")) returns 45.
- input() always returns a string.

## Arithmetic operators

- / returns the division result.
- // returns the floored quotient.
- % returns the remainder.

Example:
47 // 6 = 7
47 % 6 = 5

## Comparison operators

At least  = >=
At most   = <=
More than = >
Less than = <

== compares values.
= assigns values.

## Logical operators

and : Both conditions must be True.
or  : At least one must be True.
not : Reverses the Boolean result.

Logical precedence:
1. not
2. and
3. or

Evaluate parentheses first.

not (True and False)
= not False
= True

## Conditional statements

if total_spending >= 2000:
    customer_category = "platinum"
elif total_spending >= 1000:
    customer_category = "gold"
else:
    customer_category = "other"

Things to remember:

- Always use a colon.
- Indent the code inside each condition.
- Check higher spending thresholds first
  when using >=.
- Use business eligibility thresholds,
  not the customer's actual spending.
- Only the first matching branch executes.
- else does not require a condition.

## Dynamic inputs

customer_name = input("Enter customer name: ")
total_spending = float(input("Enter spending: "))
total_orders = int(input("Enter orders: "))
membership_status = input("Member? ").strip().lower()

## Business calculations

average_order_value = total_spending / total_orders

discount_amount = total_spending * discount_percentage / 100

final_payable_amount = total_spending - discount_amount

- Check for zero orders before dividing.
- Use variables instead of hardcoded values.

## Output formatting

print(f"Total spending: £{total_spending:.2f}")
print(f"Discount percentage: {discount_percentage}%")

- .2f displays two decimal places.
- Use lowercase snake_case variable names.

## Running Python

Save using Ctrl + S.

python scratch.py

There must be a space between python
and the filename.

## Personal learning reminder

Understanding a concept and writing code
independently are different skills.

Break every business problem into inputs,
conditions, calculations, outputs and testing.

Practice coding without copying previous
solutions.

Test different conditions and boundary values
before considering a program complete.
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

# Employee Salary Calculator

# input values
basic_salary = float(input("Enter basic monthly salary: "))
bonus_percent = float(input("Enter bonus percentage: "))
tax_percent = float(input("Enter tax percentage: "))

# calculations using arithmetic operators
bonus_amount = basic_salary * bonus_percent / 100
salary_after_bonus = basic_salary + bonus_amount
tax_amount = salary_after_bonus * tax_percent / 100
final_salary = salary_after_bonus - tax_amount

# output
print("Bonus Amount:", bonus_amount)
print("Tax Amount:", tax_amount)
print("Final Monthly Salary:", final_salary)

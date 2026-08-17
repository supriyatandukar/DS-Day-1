# Create a variable name and store your name in it. Print the variable.
name = "Supriya Tandukar"
print(name)

# Create three variables student_name, age, course, and store your details and print all three.
student_name = "Cherry"
age = 21
course = "Arts"
print(student_name, age, course)

# Create two variable a and b. Store any numbes and print their sum, difference, product, and quotient.
a = 7
b = 6
sum = a+b
diff = a-b
prod = a*b
quot = a/b
print("Sum:", sum)
print("Difference:", diff)
print("Product:", prod)
print("Quotient:", quot)

# Create variables for product_name, product_price, quantity, and calculate and print the total price.
product_name = "Laptop"
product_price = 235000
quantity = 5
total = product_price * quantity
print("Total Price:", total)

# Create a variable marks and store your marks. Print: My marks are: ___
marks1 = 90
marks2 = 95
marks3 = 80
marks4 = 85
marks5 = 96
marks6 = 93
print(f"My marks are: in English {marks1}, in Nepali {marks2}, in Science {marks3}, in Social Studies {marks4}, in Health {marks5}, in Computer Science {marks6}")

# Swap the values of two variables
a = 10
b = 20
a, b = b, a
print(f"The value of a after swapping is {a}.")
print(f"The value of b after swapping is {b}.")

# Create a variable city anaad update its value.
city = "Kathmandu"
print("City before update:", city)
update = input("Enter the new city name: ")
city = update
print("City after update: ", city)

# Create a variable salary, increase salary by 5000 and print the new salary.
salary = int(input("Enter your current salary: "))
salary += 5000
print(f"New salary: {salary}")

# Create a variable for length and width of a rectangle, calculate area
l = int(input("Enter the length of a rectangle: "))
w = int(input("Enter the width of a rectangle: "))
area = l * w
print(f"The area of reactangle is: {area}")


# Adavnced Variable Questions
# Student Result System
student_name = input("Enter your name: ")
eng = int(input("Enter your English Marks: "))
math = int(input("Enter your Math Marks: "))
sci = int(input("Enter your Science Marks: "))
total = eng + math + sci
avg = (total) / 3

print(f"Student name: {student_name}")
print(f"Total marks: {total}")
print(f"Average marks: {avg:.2f}")

# Salary Calculator
basic_salary = int(input("Enter your current salary: "))
bonus_percent = int(input("Enter your bonus percent: "))
tax_percent = int(input("Enter youtr tax percent: "))

bonus = basic_salary * bonus_percent / 100
tax = basic_salary * tax_percent / 100
finalSalary = basic_salary + bonus - tax
print(f"You got Rs.{bonus} bonus \n with Rs.{tax} tax \n After calculating all, your final salary is Rs.{finalSalary}.")

# Currency Convertor
usd = int(input("Enter the USD Curency: $"))
npr = 152.28
exchange_rate = usd * npr
print(f"The value of {usd}$ is {exchange_rate}")

# Shopping Bill System
price1 = int(input("Enter first item price"))
price2 = int(input("Enter second item price"))
price3 = int(input("Enter third item price"))
discount_percent = 25

total_price = price1+price2+price3
discount_amt = discount_percent / 100 * total_price
final_amt = total_price - discount_amt

print(f"Total Price: {total_price}")
print(f"Discount: {discount_amt}")
print(f"Final Price: {final_amt}")

# BMI Calculator
weight = float(input("Enter your weight (in kg): "))
height = float(input("Enter your height (in cm): "))
height = height/100
BMI = weight / (height * height)

print(f"Your BMI is {BMI:.2f}.")
if BMI<18.5:
    print("You are underweight!")
elif BMI < 25:
    print("You are normal weight.")
elif BMI < 30:
    print("You are overweight.")
else:
    print("You are obese!")


# Employee Information
name = "Supriya Tandukar"
age = 22
dept = "IT"
salary = 20000

age += 1
salary += salary * 10/100

print("\nUpdated Employee Information")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Department: {dept}")
print(f"Salary: Rs.{salary:.2f}")

#Multiple Value Storage
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter third number: "))
sum = a+b+c
avg = sum/3
print(f"The total sum is {sum}.")
print(f"The average is {avg:.2f}.")
# largest
if a > b and a > c:
    largest = a
elif b > a and b > c:
    largest = b
else:
    largest = c
print(f"The largest number is {largest}.")
# smallest
if a < b and a < c:
    smallest = a
elif b < a and b < c:
    smallest = b
else:
    smallest = c
print(f"The smallest number is {smallest}.")

# Time Convertor
min = int(input("Enter the minutes you want to convert: "))
hours = min // 60
rem_min = min % 60
print(f"The time is {hours} hrs and {rem_min} mins.")

sec = int(input("Enter the seconds you want to convert: "))
hours = sec // 3600
rem_sec = sec % 3600
mins = rem_sec // 60
sec = rem_sec % 60

print(f"The time is {hours} hrs, {mins} mins and {sec} secs.")


# Project Based Advanced Variable Questions
# Smart Electricity Billing System
customer_name = input("Enter your name: ")
units = int(input("Enter your units: "))

# 100 - 5, 200 - 7, above 10
# 500 units
# 100 of 500 * 5 = 500
# 100 of 500 * 7 = 700 (700+500=1200)
# 300 of 500 * 10 = 3000 (4200)
# 500-100 = 400

remain_unit1 = units - 100
remain_unit2 = remain_unit1 - 100
if units <= 100:
    bill = units * 5
elif units >= 100:
    bill1 = 100 * 5
    bill = (remain_unit1 * 7) + bill1
    if remain_unit1 <= 100:
        bill = remain_unit1 * 7 + bill1
    elif remain_unit1 >= 100:
        bill2 = 100 * 7 
        bill = (remain_unit2 * 10) + bill2 + bill1

print(f"Name: {customer_name}")
print(f"Bill: {bill}")





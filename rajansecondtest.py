# qus.1
percentage = float(input("Enter your percentage: "))

if percentage > 90:
    print("Grade A")
elif percentage > 80 and percentage <= 90:
    print("Grade B")
elif percentage >= 60 and percentage <= 80:
    print("Grade C")
else:
    print("Grade D")

#qus.2
age1 = int(input("Enter age of person 1: "))
age2 = int(input("Enter age of person 2: "))
age3 = int(input("Enter age of person 3: "))
age4 = int(input("Enter age of person 4: "))

youngest = min(age1, age2, age3, age4)

print("Youngest age is:", youngest)

#qus.3
salary = float(input("Enter your salary: "))
years = int(input("Enter years of service: "))

if years > 10:
    bonus_percent = 10
elif years >= 6 and years <= 10:
    bonus_percent = 8
else:
    bonus_percent = 5

bonus_amount = salary * bonus_percent / 100

print("Bonus percentage:", bonus_percent, "%")
print("Net bonus amount:", bonus_amount)

# qus.5
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

nums = [a, b, c]
nums.sort()

print("Second largest number is:", nums[1])

#qus.6
price = float(input("Enter marked price: "))

if price > 10000:
    discount_percent = 20
elif price > 7000 and price <= 10000:
    discount_percent = 15
else:
    discount_percent = 10

discount = price * discount_percent / 100
net_amount = price - discount

print("Discount:", discount)
print("Net amount to pay:", net_amount)

#qus.4
units = int(input("Enter total units: "))
bill = 0

if units <= 100:
    bill = 0

if units > 100 and units <= 200:
    bill = (units - 100) * 5

if units > 200:
    bill = (100 * 5) + (units - 200) * 10

print("Total Electricity Bill = Rs", bill)

#qus.7

eng = int(input("Enter English marks: "))
math = int(input("Enter Math marks: "))
sci = int(input("Enter Science marks: "))
soc = int(input("Enter Social Studies marks: "))

if eng > 80 and math > 80 and sci > 80 and soc > 80:
    print("Science Stream")
elif eng > 80 and math > 50 and sci > 50:
    print("Commerce Stream")
elif eng > 80 and soc > 80:
    print("Humanities Stream")
else:
    print("No stream allotted")

#qustion.8
num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Hello")
else:
    print("Bye")

# qus.9
num = int(input("Enter a number: "))

last_digit = num % 10

if last_digit % 3 == 0:
    print("Last digit is divisible by 3")
else:
    print("Last digit is not divisible by 3")

    #qustion.10
    num = int(input("enter the number"))
    if num>=100 and num<=999:
        print("three digit")
    else:
        print("not three digit")
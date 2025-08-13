# ___VARIABLES____
name = "Kiruthika"
age  = 19
city = "Chennai"
print(f"I am {name}, Am {age} years old, I live in {city}.")

#____DATA TYPES_____
x = 12
y = 12.5
z = 3 + 4j
s = "Life"
l = [1,2,3,'four','five']
t = ("Let","Live","Life")
d = {'key':'value'}
print(type(x))
print(type(y))
print(type(z))
print(type(s))
print(type(l))
print(type(t))
print(type(d))

#___TYPE CASTING_____
float_input = float(input("Enter a number:"))
int_output  = int(float_input)
str_output  = str(float_input)
print(f"Integer:{int_output}")
print(f"String:{str_output}")

#___USER INPUT & OUTPUT_____
x = int (input("Enter a number:"))
y = int (input("Enter a number:"))
sum_result = x + y
difference_result = x - y
product_result =  x * y 
print(f"Sum:{sum_result}")
print(f"Difference:{difference_result}")
print(f"Product:{product_result}")

#___SWAP 2 NUMBERS___
a = 5
b = 2
a,b = b,a 
print(a)
print(b)

#___AVERAGE____
n1=int(input("Enter a number:"))
n2=int(input("Enter a number:"))
n3=int(input("Enter a number:"))
n4=int(input("Enter a number:"))
n5=int(input("Enter a number:"))
average = n1 + n2 + n3 + n4 + n5 / 5
print(f"Average:",average)

#___AGE____
current_year = int(input("Enter the present year:"))
birth_year   = int(input("Enter your birth year:"))
age    = current_year - birth_year
print(f"Your Age is:{age}")

#___AREA OF RECTANGLE_____
length = float(input("Enter length:"))
width  = float(input("Enter width:"))
area   = length * width
print(f"Area of the rectangle:{area}")

#____NAME_____
first_name = input("Enter your first name:")
last_name = input("Enter your last name:")
print(f"Your name is:",first_name + " "+ last_name)

#____FAHRENHEIT_____
celsius = float(input("Enter the temperature in Celsius:"))
fahrenheit = (celsius * 9/5)+ 32
print(f"{celsius} degree Celsius is equal to {fahrenheit} degree Fahrenheit.")

#____INT,FLOAT,STRING_____
user_input = input("Enter the input:")
if user_input.isdigit():
  print("The input is integer.")
else:
  try:
    float_value = float(user_input)
    print("The input is float.")
  except ValueError:
    print("the input is string.")  

#___MARKS TOTAL & AVERAGE_____
sub1= float(input("Enter the marks for coding:"))
sub2 = float(input("Enter the marks for aptitude:"))
sub3 = float(input("Enter the marks for viva:"))
total = sub1 + sub2 + sub3
average = total / 3
print("Totak marks:",total)
print("Average:",average)

#____------OPERATORS , CONDITIONALS & LOOPS ---------_______________

a = 10
b = 5
#___ARITHMETIC OPERATOR_____
sum = a + b
difference = a - b
multiply = a * b 
divide = a / b 
modules = a % b 
exponentiation = a ** b 
floor_div = a // b 
print(floor_div)
print(f"Results:{difference}")
print("Result:",sum)
#___RELATIONAL OPERATOR_____
is_equal = a == b 
is_not_equal = a != b
is_greater = a > b 
is_less = a < b 
is_greater_equal = a >= b
is_less_equal= a <= b 
print(is_less)
print(is_not_equal)
#___LOGICAL OPERATOR_____
logical_and = (a > 5) and (b == 5)
logical_or = ( a > 10) or (b > 10)
logical_not = not (a > 5) 
print(logical_and)
print(logical_not)
print(logical_or)
#__ASSIGNMENT OPERATOR___
c = 10
c += 5
c -= 3
c *= 2
c /= 4
c %= 15
c **= 5
c //= 1
print("Result:",c)

#___ODD OR EVEN_____
n = int(input("Enter a number:"))
if n % 2 == 0:
    print(f"The given number {n} is even")
else:
    print(f"The given number {n} is odd")

#___LARGEST OF 3 NUMBERS_____
n1 = float(input("Enter a number:"))
n2 = float(input("Enter a number:"))
n3 = float(input("Enter a number:"))
if n1 >= n2 and n1 >= n3:
    largest = n1
elif n2 >= n3 and n2 >= n1:
    largest = n2 
else:
    largest = n3 
numbers = [n1,n2,n3]
largest = max(numbers)
print("The Largest number :",largest)  

#____FOR LOOP_____
n = 11     
for i in range(1,n):
    print(i)

for n in range(1,11):
    print(n)

#____WHILE LOOP_____
sum = 0
n = 1
while n <= 100:
    sum += n
    n += 1
print(sum) 

#___MULTIPLICATION TABLE____
n = int(input("Enter a number:"))
for i in range(1,11):
    print(f"{i} x {n} = {n * i}")

#___COUNT DIGITS____
n = 768543290873
count = 0
while n > 0 :
    n //= 10
    count +=1
print(f"Number of digits:",count)

#____PRIME NUMBER_____
n = int(input("Enter a number:"))
is_prime = True
if n < 2:
    is_prime = False
else:
    for i in range(2,int(n ** 0.5)+1) :
      if n % i == 0:
        is_prime = False
        break
      
if is_prime:
   print(f"{n} is prime")
else:
   print(f"{n} not a prime")   

#___FACTORIAL_____
n = 5
factorial = 1
for i in range(1,n+1):
    factorial *= i
print(f"The Factorial of {n} is {factorial}") 

#___PRIME NUMBERS BETWEEN 1 & 50_____
for n in range(2,51):
    is_prime = True
    for i in range(2,int(n ** 0.5)+1):
        if n % i == 0:
         is_prime = False
         break
    if is_prime:
        print(n)  

#___SUM OF EVEN NUMBERS FROM 1 TO N_____
n = int(input("Enter a number:"))  
even_sum = 0
for n in range(1,n+1):
    if n % 2 == 0:
        even_sum += n
print(f"The sum of all even numbers from 1 to {n} is: {even_sum}")  

#_____REVERSE A NUMBER____
n = int(input("Enter a number:")) 
reverse_number = str(n)[::-1]
print("Reversed number:",reverse_number)
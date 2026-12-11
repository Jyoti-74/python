# part 1

#name = input("Enter your name: ")
#age = int(input("Enter your age: "))    
#print(f"Hello, {name}! You are {age} years old.")

#person = {
   # "first_name": "Tony",
  #  "last_name": "Stark",
 #   "age": 53,
#    "height": 1.85,
#}

#print(person)

# part 2

#type Conversion & type Casting
#age = input("Enter your age: ")
#new_age = int(age) + 1
#print(new_age)
#print (float(new_age))
#bool(),str()

#print (1+2.6)
#print (1+int(2.6))

#a = int(input("Enter a : "))
#b = int(input("Enter b : "))

#print (a+b)
#print (a-b)
#print (a*b)
#print (a/b)

#name = "Tony Stark"

#string operations
#print(name.upper())
#print(name.lower())
#print(name.title())
#print (name)
#print (name.find("S"))
#print (name.find("b"))
#print (name.replace("Tony Stark", "Iron Man")). 
#print ('x' in name)#true
# reserved keywords
#abcd="abc"
#price1 = float(input("Enter the price of product 1: "))
#price2 = float(input("Enter the price of product 2: "))
#price3 = float(input("Enter the price of product 3: "))

#total = price1 + price2 + price3
#average = total / 3

#print(f"Total bill amount: {total:.2f}")
#print(f"Average price: {average:.2f}")

#superhero = input("Enter a superhero name: ")

#if superhero.startswith(("S", "s")):
 #   print("The name starts with S.")
#else:
 #   print("The name does not start with S.")
 
 # Part 3
 
 # arithmetic operations
 
#print( 5 + 2 )
#print( 5 - 2 )
#print( 5 * 2 ) 
#print( 5 / 2 )
#print( 5 // 2 )   
#print( 5 % 2 )
#print( 5 ** 2 )

# assignment operators
#x = 5
#x = x + 2
#x+= 2

#print(x)

#ans =(2+5)*3
#print(ans)

# Comparison operators

#print(5 > 2)
#print(5 < 2)
#print(5 >= 2)
#print(5 <= 2)
#print(5 == 2)
#print(5 != 2)  

# Logical operators
#print(5 < 2)and (3 > 12)
#print(5 < 2) or (3 > 12)
#print(not(5 < 2) and (3 > 12))
#print(not(5 < 2) or (3 > 12))
#print(not(5 < 2) and not(3 > 12))
#print(not(5 < 2) or not(3 > 12))
#print(not(5 < 2) and not(3 > 12))
#print(not(5 < 2) or not(3 > 12))
#print(not(5 < 2) and not(3 > 12))
#print(not(5 < 2) or not(3 > 12))

# Conditional statements

#age = 24
#if age >= 18:
 #   print("You are an adult")
  #  print("You can drive / vote")
#else:
 #   print("You cannot drive / vote")

#print("end of code")

#mark =   int(input("Enter your mark: "))
#if mark >= 90:
#    print("A+")
#elif mark >= 80:
#        print("A")
#elif mark >= 70:
#    print("B")
#elif mark >= 60:
#    print("C")


# Simple calculator
#a = float(input("Enter the first number (a): "))
#operation = input("Choose an operation (+, -, *, /, %, **): ")
#b = float(input("Enter the second number (b): "))

#if operation == "+":
#    result = a + b
#elif operation == "-":
#    result = a - b
#elif operation == "*":
#    result = a * b
#elif operation == "/":
#    if b == 0:
#        print("Error: cannot divide by zero.")
#        result = None
#    else:
#        result = a / b
#elif operation == "%":
#    if b == 0:
#        print("Error: cannot find the remainder with zero as the divisor.")
#        result = None
#    else:
#        result = a % b
#elif operation == "**":
#    result = a ** b
#else:
#    print("Error: unsupported operation.")
#    result = None

#from unittest import result


#if result is not None:
#    print(f"{a} {operation} {b} = {result}")


        
# Park 4

# counter = 0


# Guessing number game
import random

secret_number = random.randint(1, 100)
guess_count = 0

print("I'm thinking of a number from 1 to 100.")

while True:
    try:
        guess = int(input("Your guess: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    guess_count += 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("thank you for playing!")
        break

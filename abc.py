# # # Function to check whether a number is palindrome or not
# # def check_palindrome():
# #     num = int(input("Enter a number: "))
# #     temp = num
# #     rev = 0

# #     while num > 0:
# #         digit = num % 10
# #         rev = rev * 10 + digit
# #         num = num // 10

# #     if temp == rev:
# #         print(f"{temp} is a palindrome number.")
# #     else:
# #         print(f"{temp} is not a palindrome number.")

# # # Main program
# # check_palindrome()



# # # Function to check if a number is Armstrong or not
# # def is_armstrong(num):
# #     # Convert number to string to find number of digits
# #     digits = str(num)
# #     n = len(digits)
    
# #     # Calculate the sum of each digit raised to the power of n
# #     sum_of_powers = sum(int(digit) ** n for digit in digits)
    
# #     # Return True if Armstrong, else False
# #     return sum_of_powers == num

# # # Main program
# # number = int(input("Enter a number: "))

# # # Function call and output
# # if is_armstrong(number):
# #     print(number, "is an Armstrong number.")
# # else:
# #     print(number, "is not an Armstrong number.")



# # # Function to find factorial using recursion
# # def factorial(n):
# #     if n == 0 or n == 1:   # Base case
# #         return 1
# #     else:
# #         return n * factorial(n - 1)  # Recursive call

# # # Main program
# # num = int(input("Enter a number: "))

# # if num < 0:
# #     print("Factorial is not defined for negative numbers.")
# # else:
# #     print("Factorial of", num, "is:", factorial(n  um))



# # # Function to find sum of n natural numbers using recursion
# # def sum_natural(n):
# #     if n == 0:           # Base case
# #         return 0
# #     else:
# #         return n + sum_natural(n - 1)   # Recursive call

# # # Main program
# # num = int(input("Enter a positive integer: "))

# # if num < 0:
# #     print("Please enter a positive integer.")
# # else:
# #     print("Sum of first", num, "natural numbers is:", sum_natural(num)) 



# # # Define the string
# # string = "ananananananana"

# # # Count occurrences of 'a'
# # count_a = string.count('a')

# # # Display result
# # print("The number of 'a' in the string is:", count_a)


# # Input string
# string = "Hello123@World!"

# # Initialize counters
# alphabets = 0
# digits = 0
# special = 0

# # # Loop through each character in the string
# # for ch in string:
# #     if ch.isalpha():
# #         alphabets += 1
# #     elif ch.isdigit():
# #         digits += 1
# #     else:
# #         special += 1

# # # Display the results
# # print("Alphabets:", alphabets)
# # print("Digits:", digits)
# # print("Special Characters:", special)






# #First character of each word
# text = input("Enter a string: ")

# words = text.split()   # splits the string into a list of words
# print("First character of each word:")

# for w in words:
#     print(w[0], end=' ')







# # Create an empty dictionary
# students = {}

# # Number of students
# n = int(input("Enter number of students: "))

# # Input names and marks
# for i in range(n):
#     name = input(f"Enter name of student {i+1}: ")
#     marks = float(input(f"Enter marks of {name}: "))
#     students[name] = marks  # Add to dictionary

# # Display the dictionary
# print("\nStudent Records:")
# for name, marks in students.items():
#     print(f"{name}: {marks}")
#     print(students)


# Create an empty dictionary
students = {}

# Input number of students
n = int(input("Enter number of students: "))

# Take input for names and marks
for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    marks = float(input(f"Enter marks of {name}: "))
    students[name] = marks

# Create a new dictionary for students scoring more than 50
passed_students = {}

for name, marks in students.items():
    if marks > 50:
        passed_students[name] = marks

# Print the new dictionary
print("\nStudents scoring more than 50 marks:")
print(passed_students)

# (Optional) Print just the keys (names)
print("\nNames of students scoring more than 50 marks:")
for name in passed_students.keys():
    print(name)
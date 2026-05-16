# My basic calculator project
print("Welcome to my calculator!")
print("--------------------------")

# Ask user what they want to do
print("Select an option: ")
print("1 - Addition")
print("2 - Substraction")
print("3 - Multiplication")
print("4 - Division")

user_choice = input("Enter your choice: ")

# Get numbers from user
first_number = float(input("Type first number: "))
second_number = float(input("Type second number: "))

# Perform calculation
if user_choice == "1":
    answer = first_number + second_number
    print("Your answer is: ", answer)
    
elif user_choice == "2":
    answer = first_number - second_number
    print("Your answer is: ", answer)

elif user_choice == "3":
    answer = first_number * second_number
    print("Your answer is: ", answer)
    
elif user_choice == "4":
        if second_number == 0:
            print("Oops! You cannot divide by zero.")
        else:
            answer = first_number / second_number
            print("Your answer is: ", answer)

else:
    print("That is not a valid option.Please run the program again.")           
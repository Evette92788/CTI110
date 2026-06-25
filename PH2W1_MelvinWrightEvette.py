#Evette Melvin Wright
#6/24/2026
#P1HW2
#create a program that has nicly formatted output 


#Ask user to enter their budget
from turtle import right


budget = float(input("Enter your budget: ")) 
print(f"Your budget is: ${budget:.2f}")





#Ask user to enter travel destination
destination = input("Enter your travel destination: ")

#Ask user for amount they will spend on gas
gas_expense = float(input("Enter the amount you will spend on gas:"))
print(f"Your gas expense is: ${gas_expense:.2f}")

#Ask user for amount they will spend on accommodation
accommodation_expense = float(input("Enter the amount you will spend on accommodation:")) 
print(f"Your accommodation expense is: ${accommodation_expense:.2f}")

#Ask user for amount they will spend on food
food_expense = float(input("Enter the amount you will spend on food: "))
print(f"Your food expense is: ${food_expense:.2f}")

#Add expenses
total_expenses = gas_expense + accommodation_expense + food_expense

#Subtract expenses from budget
remaining_budget = budget - total_expenses
print("--------------Travel Expenses-----------------")

#Display results
print(f"Destination: \t\t {destination:}")
print(f"Travel Budget: \t\t ${budget:.2f}")
print(f"gas expense: \t\t ${gas_expense:.2f}")
print(f"Accommodation expense: \t ${accommodation_expense:.2f}")
print(f"Food expense: \t\t ${food_expense:.2f}")
print("----------------------------------------------")
print(f"Remaining Budget: \t ${remaining_budget:.2f}")


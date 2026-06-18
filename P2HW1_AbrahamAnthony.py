 # Your Name: Antony Abraham
 # Date: 18 JUNE 2026
 # Assignment Name: P2HW1
 # A brief description of the project: Formatting using python string f-string formatting to display travel expenses in a clear and organized way. 
 # The program prompts the user for their budget, destination, and estimated expenses for gas, accommodation, and food. It then calculates total expenses and remaining budget, displaying all information in a formatted manner. 


# Instructions:
# Notice the amounts appear as float, so make sure whatever the user enters is converted to float.
# A dollar sign ($) must appear right before the amounts and all money values displayed as output must have two places after the decimal.
# Notice that the destination and money values displayed in the output are all lined up nicely in a column. Your output must also be be formatted this way.
#Formatting is done by specifying the width allotted for the corresponding strings.


print("This program calculates and displays travel expenses")

# Ask user to enter their budget for the trip.  This will be float value assigned to the budget variable just to allow for a dollar amount with cents.
budget = float(input("\nEnter your budget for the trip: $"))

# Ask user to enter travel destination. This will be a string assigned to the destination variable since it is text.
destination = input("\nEnter your travel destination: ")

# Ask user for amount they will spend on gas. This will be float value assigned to the gas_cost variable to allow for a dollar amount with cents.
gas_cost = float(input("\nHow much do you think you will spend on gas? $"))

# Ask user for amount they will spend on accommodation. This will be float value assigned to the accommodation_cost variable to allow for a dollar amount with cents.
accommodation_cost = float(input("\nApproximately, how much will you need for accommodation/hotel? $"))

# Ask user for amount they will spend on food. This will be float value assigned to the food_cost variable to allow for a dollar amount with cents.
food_cost = float(input("\nLast, how much do you need for food? $"))

sym = '-'
line = sym * 15
bline = sym * 45

print(f"\n{line}Travel Expenses{line}") # Print a line of dashes, followed by the title "Travel Expenses", and another line of dashes to create a header for the expenses section.

print(f'{"Location:":<25} {destination}')
print(f'{"Initial Budget:":<25} ${budget:,.2f}') # Format the budget variable to display as a dollar amount with commas and 2 decimal places.
print(f'{"Fuel:":<25} ${gas_cost:,.2f}') # Format the gas_cost variable to display as a dollar amount with commas and 2 decimal places.
print(f'{"Accommodation:":<25} ${accommodation_cost:,.2f}') # Format the accommodation_cost variable to display as a dollar amount with commas and 2 decimal places.
print(f'{"Food:":<25} ${food_cost:,.2f}') # Format the food_cost variable to display as a dollar amount with commas and 2 decimal places.

# Add expenses
total_expenses = gas_cost + accommodation_cost + food_cost # Calculate total expenses by adding the gas_cost, accommodation_cost, and food_cost variables together and assigning the result to the total_expenses variable.

# Subtract expenses from budget
remaining_budget = budget - total_expenses # Calculate remaining budget by subtracting the total_expenses variable from the budget variable and assigning the result to the remaining_budget variable.

# Display results
print(bline) # Print a line of dashes to create a footer for the expenses section.
print(f'\n{"Remaining Budget:":<25} ${remaining_budget:,.2f}\n') # Format the remaining_budget variable to display as a dollar amount with commas and 2 decimal places.
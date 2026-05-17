# Wallace Tyner
# SDC205L - Developing an Application Menu

from datetime import datetime

# Displaying the application title first
print("WallaceTyner's Spreadsheet Automation Menu")

# Showing the menu choices to the user
print("Choose a number from the following options")
print("1. Input Data")
print("2. View Current Data")
print("3. Generate Report")

# The next line retrieves the inputted option and stores into the variable called user_choice
user_choice = input()

# Displaying the user's selected option with the current date and time
print("You selected", user_choice, "at", datetime.now())

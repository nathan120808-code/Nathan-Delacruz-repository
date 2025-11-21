my_d1 = {'1': 31 , '2': 28, '3': 31, '4': 30, '5': 31, '6': 30, '7': 31, '8': 31, '9': 30, '10': 31 , '11': 30 , '12': 31} #python dictionary containing month numbers as keys and numbers of days as values

my_d2 = {'2' : 29 } #dictionary for leap year

print("Enter the current month number (1-12):") #prompts the user to input a month number
month = input("Enter month number:") #stores user input
if month in my_d1: #checks if the input month is a valid key in the dictionary
    print("The number of days in this month is", my_d1[month])
    if month == '2':
        print("Is it a Leap year? (Y/N):") #asks the user if it's a leap year
        Leap = input("Enter Y or N:")
        if Leap.lower() == 'y' or Leap.lower() == 'yes':
          print("The number of days in this month is", my_d2[month]) #if the user confirms it's a leap year, it prints 29 days for February
        if Leap.lower() == 'n' or Leap.lower() == 'no':
         print("The number of days in this month is", my_d1[month])
    
else:
    print("Invalid month number. Please enter a number between 1 and 12.") #handles invalid input
 
     

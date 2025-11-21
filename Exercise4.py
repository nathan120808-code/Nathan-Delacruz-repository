#question 1
print("1. What is the capital of France?") #this line prints the questions
capital = input("Your answer: ") #this line prompts the user to input their answer and stores it in the variable "capital"
if capital.lower() == "paris": #this statement checks if the input is "paris" in any case. .lower() converts the input to lowercase, ignoring any capitalization made on the input.
    print("Correct!")
else:
    print("Incorrect. The correct answer is Paris.") #this statement is executed if the input is not "paris".


#question 2
print("2. What is the capital of Germany?")
capital = input("Your answer:")
if capital.lower() == "berlin": #the colon at the end of this statement determines a new block of code
    print("Correct!")
else:
    print("Incorrect, The correct answer is Berlin.")


#question 3
print("3. What is the capital of Greece?")
capital = input('Your answer:')
if capital.lower() == "athens":
    print("correct!")
else:
    print('Incorrect, The correct answer is Athens.')


#question 4
print("4. What is the capital of Italy")
capital = input('Your answer:')
if capital.lower() == "rome":
    print("Correct!")
else:
    print('Incorrect, The correct answer is Rome.')


#question 5
print("5. What is the capital of Switzerland?")
capital = input("Your answer:")
if capital.lower() == "bern":
    print('Correct!')
else:
    print("Incorrect, The correct answer is Bern.")


#question 6
print ("6. What is the capital of the United Kingdom?")
capital = input("Your answer:")
if capital.lower() == 'london':
    print('Correct!')
else:
    print('Incorrect, the answer is London.')


#question 7
print('7. What is the capital of Netherlands?')
capital = input('Your answer:')
if capital.lower() == 'amsterdam':
    print('Correct!')
else:
    print('incorrect, the answer is Amsterdam.')


#question 8
print('8. What is the capital of austria?')
capital = input('Your answer:')
if capital.lower() == 'vienna':
    print('Correct!')
else:
    print('Incorrect, the answer is Vienna.')

print('9. What is the capital of Poland?')
capital = input('Your answer:')
if capital.lower() == 'warsaw':
    print('Correct!')
else:
    print('Incorrect, the answer is Warsaw.')

print('10. What is the capital of Spain?.')
capital = input('Your answer:')
if capital.lower() == 'madrid':
    print('Correct!')
else:
    print('Incorrect, the answer is Madrid.')

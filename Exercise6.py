password = '12345'
attempts = 5


print("Input password:") #initial prompt
user_input = input() #initial input
if user_input == password: #check if input matches password - the equals differentiates between assignment(=) and comparison(==)
    print("Access granted")
    
else: 
    print("Wrong password. Try again")#prompt if wrong
    print(f"You have {attempts -1} attempts left:") #f-string to show attempts left and decreases it by 1
    attempts -= 1#decrement
    while attempts> 0: #while attempts are more than zero - then the following conditions below would be executed
        print("Input password:")
        user_input = input() #prompts the user again to input a password
        if user_input == password: #ensures the correct password is inputed for this specific prompt
            print ("Access granted")
            break #breaks from the loop after the correct password was inputed
        else:
            attempts -= 1 #decrements attempts again if the wrong password was inputed
            if attempts == 0: #ensuring all attempts were used up
                print("Access denied, the authorities have been notified") #prompts when all attempts were used
            else:
                print("Wrong password. Try again") #prompts the following message
                print(f"You have {attempts} attempts left") #prompts the following message with the remaining attempts
                    
       

    

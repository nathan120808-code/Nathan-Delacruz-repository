def main():
    try: #try statement will check for potential errors or exceptions
        user_num = input('Enter any number: ') #user input prompt
        int_num = int(user_num) #converts input into an integer type
    except ValueError: #ValueError will check whether the given input is apropriate
        print('The given input is not calculable.') #will be prompted if input was a ValueError
        
    return int_num #returns the processed value to the calculator() function

def calculator(): #defining function for determining whether the input from the main() function is even or odd
    calc_int = main() #defines the calc_int variable into the returned variable from the main() function
    if (calc_int % 2) == 0: #checks if the variable is even
        evenmsg = (f'{calc_int} is an even number.') #determines the variable evenmsg into a text
        return evenmsg #returns the variable into the next function
    else: #goes straight towards this statement if variable doesnt meet the if statement's requirement
        oddmsg = (f'{calc_int} is an odd number.') 
        return oddmsg
    
result = calculator() #allows thhese lines of code to be ran automatically when imported
print(result)

if __name__ == "__main__": #condition allows only the below to be ran within directly the original person's device
    result = calculator() #takes all the returned variables from the calculator() function and defines them as the 'result' variable
    print(result) #prints the result variable
    
    

names = ['Jake', 'Zac',"Ian", "Ron", "Sam", "Dave"] #lists all the necessary values

user_input = input('Enter a name:') #input prompt - letting the user guess what name

if user_input.lower() == 'sam': #ensures only the 'sam' item in the list gets this specific prompt
    print(f'{user_input} is in the name list.')
    
else: #all other prompts besides 'sam' are given this prompt
    print(f'{user_input} is not the name you are searching for, try again.') 
    


    

#code 1
def hello(): #defines the hello() function
    print('Hello!') #indicates what the hello() function will do - same case for the main function below

def main():  #acts as the main function where it calls other defined functions - in this case the hello() function
    hello() #calls the hello() function

if __name__ == '__main__': #this condition ensures that the only code below this statement would run when this script is ran directly and NOT when this project was imported
    main() #calls all functions up until the main() function
    
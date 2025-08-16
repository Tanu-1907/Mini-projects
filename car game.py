print("Welcome to Car Game Simulation")
print("Are you ready to play?")
print("Enter 'Help' to read instructions of the game") 
command=" "
Started=False
while command!="quit":
    command=input(">")
    if command=="Start":
        if Started:
            print("Car already Started")
        else:
            Started=True
            print("Car Started")
    elif command=="Stop":
        if not Started:
            print("Car already Stopped")
        else:
            Started=False
            print("Car stopped")
    elif command=="Help":
        print("Enter 'Start' to start the  car")
        print("Enter 'Stop' to stop the car")
        print("Enter 'quit' to quit the game")
    elif command=="quit":
        break
    else:
        print("Sorry, I don't understand it...")

        
        
        

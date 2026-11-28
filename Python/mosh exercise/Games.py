# Guess the number game


secret_number = 9
guess_count = 0
guess_limit = 3

while guess_count < guess_limit:
    guess = int(input("Guess : "))
    guess_count += 1
    if guess == secret_number:
        print("You Won!")
        break
else:
    print("Sorry you don't win")

# Car game

user_input = " "
Started = False

while True:
    user_input = input(">>>")

    if user_input.upper() == "HELP":
        print("""
Start - To start the Car 
Stop  - To stop the car 
Quit  - To exit The game 

""")
    elif user_input.upper() == "START":
        if Started:
            print("Car Already Started ... !")

        else:
            Started = True
            print("Car Started ... Ready to go!")
    elif user_input.upper() == "STOP":
        if not Started:
            print("Car is already stopped ...")
        else:
            Started = False
            print("Car Stoped...")
    elif user_input.upper() == "QUIT":
        print("Game Exited ...")
        break
    else:
        print("I don't understand that ...")

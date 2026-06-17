import random
nu=0
at= 0 

def play_game():
    nu=0
    at= 0 
    print("U can select the type of difficulty u want :")
    print("Level 1.EASY")
    print("Level 2.MEDIUM")
    print("Level 3.DIFFICULT")
    ch= int(input("Note down the level no u want to play"))

    if ch == 1 :
        print("WELOME TO THE EASIEST LEVEL OF THE GAME")
        print("Here u will be guessing the numbers from 1 to 10")
        no = random.randint(1, 10)
        print("The computer has aldready selected a number now u need to try guessing the no")



    elif ch == 2 :
        print("WELOME TO MEDIUM LEVEL OF THE GAME")
        print("Here u will be guessing the numbers from 1 to 50")
        no = random.randint(1, 50)
        print("The computer has aldready selected a number now u need to try guessing the no")


    elif ch == 3:
        print("WELOME TO THE DIFFICULT LEVEL OF THE GAME")
        print("Here u will be guessing the numbers from 1 to 100")
        no = random.randint(1, 100)
        print("The computer has aldready selected a number now u need to try guessing the no")

    while nu!= no: 
        nu = int(input("Try guessing the number"))
        if nu > no :
            print("Lower")
            at = at + 1 
        elif nu < no :
            print("Higher")
            at = at + 1
        else :
            print("BRAVO!! u guessed the number")
            print("Total no of attempts = " ,at)


            if at <= 2 :
                print("EXCELLENT!!")
            elif 3<at<5 :
                print("Good job!")
            elif at >= 5:
                print("Try better")

play_game()
pa = input("Do u want to play again Y/N-").upper()
if pa == 'Y':
    play_game()
else :
    print("Thank you for playing the game") 


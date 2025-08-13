import random

print("**************Rock-Paper-Scissors*************")
print(" 1.ROCK\n 2.PAPER\n 3.SCISSOR\n 4.EXIT")

user_score = 0
computer_score = 0

while True:
    a = int(input("ENTER YOUR CHOICE: "))

    if a == 1:
        print("YOU CHOOSED ROCK")
    elif a == 2:
        print("YOU CHOOSED PAPER")
    elif a == 3:
        print("YOU CHOOSED SCISSOR")
    elif a == 4:
        print("\nFINAL SCORES:")
        print(f"YOU: {user_score}")
        print(f"COMPUTER: {computer_score}")
        if user_score > computer_score:
            print("Over all winner YOU!!")
        elif user_score < computer_score:
            print("Over all winner COMPUTER!!")
        else:
            print("Over all MATCH DRAW!!")
        print("THANK YOU FOR PLAYING\nCOME AGAIN!!")
        break
    else:
        print("INVALID INPUT. PLEASE CHOOSE NUMBER BETWEEN 1-4")
        continue

    com = random.randint(1, 3)

    if com == 1:
        print("COMPUTER CHOSE ROCK")
    elif com == 2:
        print("COMPUTER CHOSE PAPER")
    else:
        print("COMPUTER CHOSE SCISSOR")

    if a == com:
        print("IT TIES🤝")
    elif (a == 1 and com == 3) or (a == 2 and com == 1) or (a == 3 and com == 2):
        print("YOU WIN!👫🎉")
        user_score += 1
    else:
        print("COMPUTER WINS!🤖🎉")
        computer_score += 1

    print(f"\nCURRENT SCORES - YOU: {user_score} | COMPUTER: {computer_score}\n")
    print("\n")

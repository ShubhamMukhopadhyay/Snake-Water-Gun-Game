import random
'''
1 = Snake
-1 = Water
0 = gun
'''

computer  = random.choice([1, -1, 0])

your_choice = input("Enter your choice: ")

youdict = {"s":1, "w":-1, "g":0}
youdict_2 = {1 : "snake", -1 : "water", 0 : "gun"}


you = youdict[your_choice]

print("You choose: ",youdict_2[you])
print("computer choose: ",youdict_2[computer])

if(computer == you):
    print("Its a draw")

else:
    if(computer == 1 and you == -1):
        print("You Lose!!!")

    elif(computer == 1 and you == 0):
        print("You Win!!!")

    elif(computer == 0 and you == 1):
        print("You Lose!!!")

    elif(computer == 0 and you == -1):
        print("You Win!!!")

    elif(computer == -1 and you == 0):
        print("You Lose!!!")

    elif(computer == -1 and you == 1):
        print("You Win!!!")

    else:
        print("Something went wrong !!!")


# if((computer - you)==-1 or (computer - you)==2):
#     print("You Lose!!")
# else:
#     print("you win!!")
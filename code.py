print("❤️ WELCOME TO THE GAME ❤️")
import random
comp= random.randint(1,100)
print("Hi...I am Compy....lets play a game...i bet u will enjoy it\nI have picked a number between 1 to 100...you have 🔟 chances to guess what is it?")
user=int(input("Kindly enter the number you have guessed : "))
i=1
while(user != comp):
    print("wrong guess dear...lemme give you a hint")
    i+=1
    if(i<=10):
        if(user<comp):
            print("The actual number is larger than what you have guessed\ntrails left: ",11-i)
            user=int(input("Guess again : "))
        elif(user>comp):
            print("The actual number is smaller than what you have guessed\ntrails left: ",11-i)
            user=int(input("Guess again : "))
    else:
        print("YOU LOST😢 \nThe number was ",comp,"\nBETTER LUCK NEXT TIME🥲")
        break
if(i<=10):
    print("yesssss the number was ",comp,"\n CONGRATS YOU WON🥳🥳")
    print("number of trials used : ",i)
else:
    pass

import random
r="rock"
p="paper"
s="scissors"
computer=random.choice([-1, 0, 1])
choice=input("enter your choice:")
yourdict={"r":-1,"p":1,"s":0}
reversedict={1:"Paper",-1:"Rock",0:"Scissor"}
you=yourdict[choice]
print(f"you choose {reversedict[you]}\nComputer choose  {reversedict[computer]}")
if(computer==you):
    print("draw!")
else:
    if(computer==-1 and you==1):
        print("you win!")
    elif(computer==-1 and you==0):
        print("you lose!")
    elif(computer==1 and you==-1):
        print("you lose!")
    elif(computer==1 and you==0):
        print("you win!")
    elif(computer==0 and you==1):
        print("you lose!")
    elif(computer==0 and you==-1):
        print("you win!")



        
    
    
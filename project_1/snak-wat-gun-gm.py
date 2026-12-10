#GAME MENU
k = """ WELCOME TO SNAKE🐍 Water💦 Gun🔫 GAME🎮 - |made by ultra| """
print(k.title())
print()
print("Choose the Following options available:")
menu = """1 - 🐍\n2 - 💦\n3 - 🔫"""
print(menu)

#user input k - with condition
k = int(input("Enter the num:"))
error = "Invalid input! Try again!"
k2 = ["None","Snake🐍","Water💦","Gun🔫"]
c1,c2,c3 = 1,2,3
cond = k==c1 or k==c2 or k==c3
while cond != True:
    print(error.title())
    print()
    k = int(input("Enter the num:"))
    cond = k==c1 or k==c2 or k==c3 

#computer input com
import random
numbers = [1, 2, 3]
com = random.choice(numbers)

#Game mechanics 
vic = "You Win!"
dfe = "Computer Win!"
tie = "Draw!"
print("You Choose:",k2[k])
print("Computer Choose:",k2[com])
if k==com:
    print()
    print(tie)
#user ke liye
if (k==1 and com==2):
    print()
    print(vic)
if (k==2 and com==3):
    print()
    print(vic)
if (k==3 and com==1):
    print()
    print(vic)
#computer ke liye
if (com==1 and k==2):
    print()
    print(dfe)
if (com==2 and k==3):
    print()
    print(dfe)
if (com==3 and k==1):
    print()
    print(dfe)
print()
print("GAME OVER")

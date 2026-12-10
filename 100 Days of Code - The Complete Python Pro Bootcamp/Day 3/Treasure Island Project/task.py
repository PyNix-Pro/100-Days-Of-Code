print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.\n")
print("Your mission is to find the treasure.")
crossroad = input("You reach a crossroad in the jungle which way do you go left or right(l or r, small letters only): ")
if crossroad == "r":
    print("You reach a beach successfully.\n")
    beach = input("There is an ocean do you swim or wait for a boat(a or b small letters only): ")
    if beach == "b":
        door = input("You travel through the ocean successfully now you arrive at three doors which one do you pick red, green or blue(r, g or b small letters only): ")
        if door == "r":
            print("You find a box full of treasure!\n")
            print("YOU WIN!")
        elif door == "b":
            print("You were eaten by a bear...")
        elif door == "g":
            print("A couple of ninjas kidnap you...")
        else:
            print("Please enter the correct choices.")
    elif beach == "a":
        print("A shark ate you...")
    else:
        print("Please enter the correct choices.")
elif crossroad == "l":
    print("You fell into a canyon...")
else:
    print("Please enter the correct choices.")
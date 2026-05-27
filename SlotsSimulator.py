import random

SlotItems = {
    "L" : ["♥", "♠", "♦", "A",
           "K", "Q", "J", "7"]
}

def Line():
    print("-"*33)

def Title():
    Line()    
    print("++++++++THE SLOT MACHINE++++++++")
    Line()

def lever(pull):
    if pull == "L":
        print( "    III "
                    + random.choice(SlotItems[pull])
            + " | " + random.choice(SlotItems[pull])
            + " | " + random.choice(SlotItems[pull])
            + " | " + random.choice(SlotItems[pull])
            + " | " + random.choice(SlotItems[pull]) 
            + " III  ")

def ContinueOrLeave(leaving):
    if leaving      == "y":
        return False
    
    elif leaving    == "n":
        print("Goodbye")
        return True

def RollResult():
    Line()
    Line()
    lever(roll)
    Line()
    lever(roll)
    Line()
    lever(roll)
    Line()

Title()
while True:
    roll = input("Press L and enter key to roll: ").upper()
    RollResult()
    
    Line()
    leaveGame = input("Continue? [y/n]: ").lower()
    Line()
    Line()
    if ContinueOrLeave(leaveGame):
        break
    else:
        continue


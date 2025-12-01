import random
import sys
from time import sleep
import os

def Clean():
    clear = "cls" if os.name == "nt" else "clear"
    os.system(clear)

# Random lives between 2 and 4
lifeCount = random.randint(2,4)
ammoTypes = [True, False]

Player = lifeCount
Dealer = lifeCount
chamber = []

def LoadAmmo():
    global chamber
    
    ammoCount = random.randint(2,6)

    while len(chamber) < ammoCount:
        chamber.append(random.choice(ammoTypes))

    liveCount = chamber.count(True)
    blankCount = chamber.count(False)

    print("\n========================================")
    print("        RELOADING THE CHAMBER...        ")
    print("========================================")
    sleep(2)
    print(f"Ammo: {liveCount} LIVE | {blankCount} BLANK")
    print("----------------------------------------\n")
    sleep(2)


def CheckAmmo():
    if len(chamber) == 0:
        print("\n[!] The chamber is empty...")
        sleep(1)
        LoadAmmo()

def CheckLives():
    print("\n========================================")
    print(f"STATUS:  You [{Player} HP]  vs  Dealer [{Dealer} HP]")
    print("========================================")
    sleep(1)
    
    if Player == 0:
        print("\n\n>>> YOU DIED! GAME OVER. <<<")
        sys.exit()
    elif Dealer == 0:
        print("\n\n>>> THE DEALER FELL! YOU WON! <<<")
        sys.exit()
    else:
        return


def Shoot(target):
    global Player, Dealer
    
    print(f"\n> Aiming gun at: {target.upper()}...")
    sleep(2)
    print("...Trigger pulled...")
    sleep(1.5)

    if chamber[0] == False:
        chamber.pop(0)
        print("\n>> CLICK! ... The round was BLANK!")
        sleep(1)
        
        if target == "player":
            CheckLives()
            PlayerTurn()
        else:
            CheckLives()
            DealerTurn()
    else:
        print("\n>> BOOOOM! ... The round was LIVE!")
        chamber.pop(0)
        sleep(1)
        
        if target == "player":
            Player -= 1
            CheckLives()
            PlayerTurn()
        else:
            Dealer -= 1
            CheckLives()
            DealerTurn()


def ShootSelf(shooter):
    global Player, Dealer
    
    print(f"\n> {shooter.upper()} put the gun to their own head...")
    sleep(2)
    print("...Breath held...")
    sleep(1.5)

    if chamber[0] == False:
        print("\n>> CLICK! ... Phew, it was BLANK!")
        chamber.pop(0)
        sleep(1)

        if shooter == "dealer":
            CheckLives()
            print("\n(Dealer plays again due to luck)")
            sleep(2)
            DealerTurn()
        else:
            CheckLives()
            print("\n(You play again due to luck)")
            sleep(2)
            PlayerTurn()
        
    else:
        print("\n>> BOOOOM! ... It was LIVE")
        chamber.pop(0)
        sleep(1)

        if shooter == "dealer":
            Dealer -= 1
            CheckLives()
            PlayerTurn()
        else:
            Player -= 1
            CheckLives()
            DealerTurn()


def PlayerTurn():
    print("\n=========================")
    print("        YOUR TURN")
    print("=========================")
    sleep(0.5)
    CheckAmmo()
    try:
        choice = int(input("1 - Shoot self (Risk)\n2 - Shoot Dealer (Attack)\n\n> Choice: "))
    except ValueError:
        print("\n[!] Enter only 1 or 2.")
        sleep(1)
        PlayerTurn()
        return

    if choice == 1:
        ShootSelf("player")
    elif choice == 2:
        Shoot("dealer")
    else:
        print("\n[!] Invalid choice")
        sleep(1)
        PlayerTurn()


def DealerTurn():
    print("\n=========================")
    print("      DEALER'S TURN")
    print("=========================")
    sleep(2)
    CheckAmmo()
    print("Dealer is thinking...")
    sleep(2)

    action = random.choice(["player", "dealer"])
    if chamber.count(True) > chamber.count(False):
        action = "player"
    
    if action == "player":
        Shoot("player")
    else:
        ShootSelf("dealer")


def StartGame():
    LoadAmmo()
    CheckLives()
    PlayerTurn()

Clean()
StartGame()
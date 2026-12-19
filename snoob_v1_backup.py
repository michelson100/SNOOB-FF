
import os
import time

RED = "\033[1;31m"
WHITE = "\033[1;37m"
RESET = "\033[0m"

def menu():
    os.system("clear")
    print(RED + """
╔════════════════════════════════╗
║       🔥 SNOOB FF 🔥           ║
║       HEADSHOT TOOL            ║
║       BLACK HEART EDITION      ║
╚════════════════════════════════╝
""" + RESET)

    print(WHITE + """
 [1] 🎯 HEADSHOT SENSITIVITY
 [2] 🔫 WEAPON SETTINGS
 [3] ⚡ DRAG HEADSHOT GUIDE
 [4] 📱 DEVICE OPTIMIZER TIPS
 [5] 👑 ABOUT SNOOB FF
 [0] EXIT
""" + RESET)

def run():
    while True:
        menu()
        choice = input(RED + "SNOOB FF >> " + RESET)

        if choice == "1":
            print("\n🎯 HEADSHOT SENSITIVITY")
            print("General: 95")
            print("Red Dot: 90")
            print("2X Scope: 85")
            print("4X Scope: 80")
            print("Sniper Scope: 50")
            print("Free Look: 75")

        elif choice == "2":
            print("\n🔫 WEAPON SETTINGS")
            print("Desert Eagle | Drag Headshot")
            print("Woodpecker   | Precise Aim")
            print("SKS / SVD    | Controlled Drag")
            print("P90 / KORD   | Short Drag")

        elif choice == "3":
            print("\n⚡ DRAG HEADSHOT GUIDE")
            print("1. Aim near the upper chest.")
            print("2. Drag smoothly upward.")
            print("3. Practice in Training Ground.")

        elif choice == "4":
            print("\n📱 DEVICE OPTIMIZER")
            print("Close background apps.")
            print("Keep enough storage free.")
            print("Use a stable internet connection.")

        elif choice == "5":
            print("\n👑 SNOOB FF")
            print("Created by BLACK HEART 🖤")
            print("Version 1.0")

        elif choice == "0":
            print("\nGOODBYE SNOOB FF!")
            break

        else:
            print("Invalid option!")

        input("\nPress ENTER to continue...")

run()


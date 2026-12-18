
import os
import json

RED = "\033[1;31m"
WHITE = "\033[1;37m"
PURPLE = "\033[1;35m"
RESET = "\033[0m"

FILE = "settings.json"

def load_settings():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {
        "General": 95,
        "Red Dot": 90,
        "2X Scope": 85,
        "4X Scope": 80,
        "Sniper Scope": 50,
        "Free Look": 75
    }

def save_settings(settings):
    with open(FILE, "w") as f:
        json.dump(settings, f, indent=4)

def sensitivity(settings):
    os.system("clear")
    print(PURPLE + "🎯 CUSTOM SENSITIVITY" + RESET)

    for name in settings:
        while True:
            try:
                value = int(input(f"{name} (0-200): "))
                if 0 <= value <= 200:
                    settings[name] = value
                    break
                print("Antre yon valè ant 0 ak 200.")
            except ValueError:
                print("Antre yon nimewo sèlman.")

    save_settings(settings)
    print("\n✅ SETTINGS SAVED!")

def menu():
    settings = load_settings()

    while True:
        os.system("clear")
        print(RED + """
╔════════════════════════════════╗
║       🔥 SNOOB FF V2.0 🔥      ║
║       BLACK HEART EDITION      ║
╚════════════════════════════════╝
""" + RESET)

        print(WHITE + """
[1] 🎯 CUSTOM SENSITIVITY
[2] ✏️ EDIT SENSITIVITY
[3] 🔫 WEAPON SETTINGS
[4] ⚡ DRAG HEADSHOT GUIDE
[5] 📱 DEVICE OPTIMIZER
[6] 💾 VIEW SAVED SETTINGS
[7] 👑 ABOUT SNOOB FF
[8] 🔄 RESET DEFAULT
[9] 🧠 SMART SENSITIVITY
[10] 📱 DEVICE PROFILE
[11] 🎮 FPS & GRAPHICS GUIDE
[12] 🎯 HEADSHOT TRAINING MODE
[13] 📊 AIM ACCURACY TRACKER
[0] EXIT
""" + RESET)

        choice = input(RED + "SNOOB FF >> " + RESET)

        if choice == "1":
            sensitivity(settings)

        elif choice == "2":
            print("\n🎯 EDIT SENSITIVITY")
            for name in settings:
                print(f"{name}: {settings[name]}")

            name = input("\nEnter setting name exactly: ")

            if name in settings:
                try:
                    value = int(input("New value (0-200): "))
                    if 0 <= value <= 200:
                        settings[name] = value
                        save_settings(settings)
                        print("✅ SETTING UPDATED!")
                    else:
                        print("❌ Value must be 0-200")
                except ValueError:
                    print("❌ Invalid number")
            else:
                print("❌ Setting not found")

        elif choice == "3":
            print("\nDesert Eagle: Drag Headshot")
            print("Woodpecker: Precise Aim")
            print("SKS / SVD: Controlled Drag")
            print("P90 / KORD: Short Drag")
        elif choice == "4":
            print("\nAim near upper chest.")
            print("Drag smoothly upward.")
            print("Practice in Training Ground.")

        elif choice == "5":
            print("\nClose background apps.")
            print("Keep storage free.")
            print("Use stable internet.")

        elif choice == "6":
            print("\n💾 SAVED SETTINGS")
            for name, value in settings.items():
                print(f"{name}: {value}")

        elif choice == "7":
            print("\n🐉 SNOOB FF V2.0")
            print("Created by BLACK HEART 🖤")
        elif choice == "8":
            confirm = input("\nReset all settings to default? (yes/no): ").lower()
            if confirm == "yes":
                settings = {
                    "General": 95,
                    "Red Dot": 90,
                    "2X Scope": 85,
                    "4X Scope": 80,
                    "Sniper Scope": 50,
                    "Free Look": 75
                }
                save_settings(settings)
                print("✅ DEFAULT SETTINGS RESTORED!")
            else:
                print("Reset cancelled.")

        elif choice == "9":
            print("\n🧠 SMART SENSITIVITY")
            weapon = input("Enter weapon (SKS/SVD/Woodpecker/Desert Eagle/P90/KORD): ").strip().lower()

            recommendations = {
                "sks": {"General": 195, "Red Dot": 185, "2X Scope": 180, "4X Scope": 160, "Sniper Scope": 100, "Free Look": 150},
                "svd": {"General": 190, "Red Dot": 180, "2X Scope": 175, "4X Scope": 165, "Sniper Scope": 110, "Free Look": 145},
                "woodpecker": {"General": 195, "Red Dot": 190, "2X Scope": 180, "4X Scope": 170, "Sniper Scope": 100, "Free Look": 150},
                "desert eagle": {"General": 200, "Red Dot": 190, "2X Scope": 175, "4X Scope": 160, "Sniper Scope": 100, "Free Look": 150},
                "p90": {"General": 190, "Red Dot": 185, "2X Scope": 170, "4X Scope": 155, "Sniper Scope": 90, "Free Look": 145},
                "kord": {"General": 185, "Red Dot": 180, "2X Scope": 170, "4X Scope": 160, "Sniper Scope": 90, "Free Look": 145}
            }

            if weapon in recommendations:
                print("\n🎯 RECOMMENDED SETTINGS:")
                for name, value in recommendations[weapon].items():
                    print(f"{name}: {value}")

                apply_now = input("\nApply these settings to SNOOB FF? (yes/no): ").strip().lower()
                if apply_now == "yes":
                    settings.update(recommendations[weapon])
                    save_settings(settings)
                    print("✅ SMART SETTINGS SAVED!")
                    print("Apply the values manually in Free Fire.")
                else:
                    print("Settings not changed.")
            else:
                print("❌ Weapon not found. Try SKS, SVD, Woodpecker, Desert Eagle, P90 or KORD.")

        elif choice == "10":
            print("\n📱 SAMSUNG GALAXY XCover Pro")
            print("🐉 SNOOB FF DEVICE PROFILE")
            print("\n🎯 RECOMMENDED STARTING SENSITIVITY:")
            profile = {
                "General": 190,
                "Red Dot": 185,
                "2X Scope": 180,
                "4X Scope": 170,
                "Sniper Scope": 100,
                "Free Look": 150
            }

            for name, value in profile.items():
                print(f"{name}: {value}")

            print("\n⚡ PERFORMANCE TIPS:")
            print("- Close background apps.")
            print("- Keep at least 5 GB storage free if possible.")
            print("- Avoid playing while the phone is overheating.")
            print("- Use stable Wi-Fi or mobile data.")
            print("- Lower graphics if the game starts lagging.")
            print("- Enable Do Not Disturb while playing.")

            print("\nℹ️ These are starting values, not guaranteed perfect settings.")
            print("Apply sensitivity values manually in Free Fire.")

        elif choice == "11":
            print("\n🎮 FPS & GRAPHICS GUIDE")
            print("📱 Device: Samsung Galaxy XCover Pro")
            print("\n⚙️ RECOMMENDED GAME SETTINGS:")
            print("- Graphics: Smooth")
            print("- High FPS: ON if available and stable")
            print("- High Resolution: OFF if the game lags")
            print("- Shadows: OFF if available")
            print("\n⚡ PERFORMANCE TIPS:")
            print("- Close unused apps before playing.")
            print("- Keep the phone cool.")
            print("- Avoid charging while playing if it overheats.")
            print("- Use a stable internet connection.")
            print("\nℹ️ Available options depend on your Free Fire version.")
            print("Test your FPS stability in Training Ground.")

        elif choice == "12":
            print("\n🎯 HEADSHOT TRAINING MODE")
            print("🐉 SNOOB FF - BLACK HEART EDITION")

            print("\n1. DESERT EAGLE")
            print("- Aim near the upper chest.")
            print("- Make a short, smooth upward drag.")
            print("- Practice 10 controlled shots.")

            print("\n2. WOODPECKER")
            print("- Focus on precise aiming.")
            print("- Wait for the crosshair to settle.")
            print("- Practice 10 accurate shots.")

            print("\n3. SKS / SVD")
            print("- Use controlled shots.")
            print("- Avoid rushing your aim.")
            print("- Practice 10 steady shots.")

            print("\n4. P90 / KORD")
            print("- Keep your crosshair around upper chest level.")
            print("- Use short upward movements.")
            print("- Practice controlling recoil.")

            print("\n🏆 DAILY CHALLENGE")
            print("- Complete 5 minutes of warm-up.")
            print("- Practice each weapon in Training Ground.")
            print("- Track your accuracy and improve gradually.")

            print("\nℹ️ Training guide only. No game files are modified.")

        elif choice == "13":
            print("\n📊 AIM ACCURACY TRACKER")
            try:
                shots = int(input("Total shots fired: "))
                headshots = int(input("Total headshots: "))

                if shots <= 0:
                    print("❌ Total shots must be greater than 0.")
                elif headshots < 0 or headshots > shots:
                    print("❌ Headshots must be between 0 and total shots.")
                else:
                    accuracy = (headshots / shots) * 100
                    print("\n🏆 YOUR TRAINING RESULTS")
                    print(f"Total shots: {shots}")
                    print(f"Headshots: {headshots}")
                    print(f"Accuracy: {accuracy:.2f}%")

                    if accuracy >= 70:
                        print("🔥 EXCELLENT AIM!")
                    elif accuracy >= 40:
                        print("💪 GOOD WORK! KEEP PRACTICING!")
                    else:
                        print("🎯 KEEP TRAINING! YOU CAN IMPROVE!")

            except ValueError:
                print("❌ Enter numbers only.")

        elif choice == "0":
            print("\nGOODBYE KING BLACK HEART!")
            break

        else:
            print("\n❌ INVALID OPTION")

        input("\nPress ENTER to continue...")

menu()


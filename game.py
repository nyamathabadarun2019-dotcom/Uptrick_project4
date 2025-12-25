# Text-Based Adventure Game
# Project 4: Text-Based Game Development

def intro():
    print("\n🏰 WELCOME TO THE LOST KINGDOM 🏰")
    print("You are a brave adventurer seeking glory and treasure.")
    print("One day, you arrive at the gates of a forgotten kingdom...\n")

def first_choice():
    print("You see two paths:")
    print("1. Enter the dark forest 🌲")
    print("2. Walk towards the ancient castle 🏯")

    choice = input("Enter your choice (1 or 2): ")
    return choice

def forest_path():
    print("\n🌲 You enter the dark forest...")
    print("You hear strange sounds. Suddenly, a wild beast appears!")

    print("1. Fight the beast ⚔️")
    print("2. Run away 🏃")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        print("\n⚔️ You fight bravely and defeat the beast!")
        print("You find a hidden treasure. YOU WIN! 🏆")
    elif choice == "2":
        print("\n🏃 You try to run but get lost in the forest.")
        print("You wander endlessly. GAME OVER ❌")
    else:
        print("\nInvalid choice. GAME OVER ❌")

def castle_path():
    print("\n🏯 You approach the ancient castle...")
    print("The gate is locked, but you see a guard.")

    print("1. Talk to the guard 🗣️")
    print("2. Try to sneak inside 🤫")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        guard_choice()
    elif choice == "2":
        print("\n🤫 You try to sneak in but get caught!")
        print("Thrown into dungeon. GAME OVER ❌")
    else:
        print("\nInvalid choice. GAME OVER ❌")

def guard_choice():
    print("\n🗣️ The guard looks at you suspiciously.")
    print("1. Tell the truth")
    print("2. Lie about your identity")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        print("\n🤝 The guard trusts you and lets you enter.")
        print("You discover the lost crown. YOU WIN! 👑")
    elif choice == "2":
        print("\n😠 The guard sees through your lie.")
        print("You are arrested. GAME OVER ❌")
    else:
        print("\nInvalid choice. GAME OVER ❌")

def start_game():
    intro()
    choice = first_choice()

    if choice == "1":
        forest_path()
    elif choice == "2":
        castle_path()
    else:
        print("\nInvalid choice. GAME OVER ❌")

# Start Game
start_game()

import random

class Player:
    def __init__(self, name):
        self.name = name
        self.health = 3
        self.found_key = False

    def lose_health(self):
        self.health -= 1
        print(f"You feel weaker... Health left: {self.health}")

    def is_alive(self):
        return self.health > 0

class MansionGame:
    def __init__(self, player):
        self.player = player
        self.secret_door = random.randint(1, 5)

    def intro(self):
        print(f"\nWelcome, {self.player.name}, to the Mansion of Lost Keys.")
        print("There are 5 doors. Behind one lies the ancient magical key of your ancestors.")
        print("The others... hold curses, traps, and forgotten memories.\n")

    def describe_room(self, choice):
        if choice == self.secret_door:
            print("You open the door... A beam of light falls on an ancient pedestal.")
            print("Upon it lies a glowing key, humming with power.")
            print("You’ve found the Key of the Bloodline!")
            self.player.found_key = True
        else:
            creepy_rooms = {
                1: "A mirror reflects a version of you that whispers your secrets.",
                2: "The walls bleed and voices chant in reverse.",
                3: "You see a frozen version of your past... begging you to leave.",
                4: "The floor vanishes and you fall... but land back unharmed. For now.",
                5: "An old woman appears and says, 'Wrong again, child.' Then vanishes."
            }
            print(f"You chose Door {choice}. {creepy_rooms.get(choice,'It’s eerily empty...')}")
            self.player.lose_health()

    def choose_door(self):
        try:
            choice = int(input("Choose a door (1–5): "))
            if choice < 1 or choice > 5:
                print("Doors are numbered 1 to 5 only.")
                return
        except ValueError:
            print("Enter a valid number.")
            return

        self.describe_room(choice)

    def play(self):
        self.intro()
        while self.player.is_alive() and not self.player.found_key:
            self.choose_door()

        if self.player.found_key:
            print(f"\n Congratulations, {self.player.name}. You’ve broken the family curse!.")
        else:
            print(f"\n The house claims another soul. Goodbye, {self.player.name}...")

# Start the game

while True:
    print("\n=== MAIN MENU ===")
    print("1. Start Game")
    print("2. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("\nEnter your name seeker: ")
        player = Player(name)
        game = MansionGame(player)
        game.play()
    elif choice == "2":
        print("\nThanks for playing. Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1 or 2.")

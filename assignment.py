# Ellie Khoo
# AM

from Character import Character

nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]

def update_name():
    print()
    new_name = input("Enter your character's new name: ")
    return new_name

def update_role():
    print()
    new_role = input("Enter your character's new role: ")
    return new_role

def update_atk_power():
    print()
    new_power = input("Enter your character's new attack power: ")
    while new_power.isdigit() == False:
        print("Input a whole number!")
        print()
        new_power = input("Enter your character's new attack power: ")

    new_power = int(new_power)
    return new_power

# function to display game menu
# validates user's choice and returns it to use in while loop
def game_menu():

    print()
    print("=============== ADVENTURE ARENA ===============")
    print()
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")
    print()
    
    choice = input("Enter an option: ")
    while choice not in ["1","2","3","4","5","6","7"]:
        print("Invalid option!")
        print()
        choice = input("Enter an option: ")

    return choice

# function to attack target
# asks user to choose target and attacker
# validates that attacker and target chosen are not the same and are valid characters
# has attacker attack target
def attack_target():

    character_names = []
    for character in characters:   
        character_names.append((character.name).lower())

    print(f"Available characters: {character_names}")
    attacker_str = ((input("Choose an attacker: ")).strip()).lower()
    while attacker_str not in character_names:
        print("That character doesn't exist!")
        attacker_str = ((input("Choose an attacker: ")).strip()).lower()

    target_str = ((input("Choose a target: ")).strip()).lower()
    while target_str not in character_names or target_str == attacker_str:
        if target_str not in character_names:
            print("That character doesn't exist!")
        elif target_str == attacker_str:
            print("You can't choose the same attacker and target!")
        target_str = ((input("Choose a target: ")).strip()).lower()

    for character in characters:
        if (character.name).lower() == attacker_str:
            attacker = character
        if (character.name).lower() == target_str:
            target = character

    attacker.attack(target)

# function that asks user to choose a character
# validates user's choice of character and returns it
def choose_character():
    character_names = []
    for character in characters:   
        character_names.append((character.name).lower())

    print(f"Available characters: {character_names}")
    char_str = ((input("Choose a character: ")).strip()).lower()
    while char_str not in character_names:
        print("That character doesn't exist!")
        char_str = ((input("Choose a character: ")).strip()).lower()
    
    for character in characters:
        if (character.name).lower() == char_str:
            char = character
    
    return char

def profile_editing_menu(char):

    choice = "0"
    while choice != "4":

        print()
        print("=============== EDIT CHARACTER PROFILE ===============")
        print()
        print("1. Change name")
        print("2. Change role")
        print("3. Change attack power")
        print("4. Return to main menu")
        print()

        choice = (input("Enter an option: ")).lower()

        if choice not in ["1","2","3","4"]:
            print("Invalid option!")
            return

        if choice == "1":
            char.change_name(update_name())
            char.show_info()
        elif choice == "2":
            char.change_role(update_role())
            char.show_info()
        elif choice == "3":
            char.change_attack_power(update_atk_power())
            char.show_info()

# get user's first choice to start while loop
choice = game_menu()

# loops through main menu and calls function for each option chosen
# displays info, trains/heals/attacks characters
# exits when option 7 is chosen
while choice != "7":
    if choice == "1":

        # displays all characters' info
        for character in characters:
            character.show_info()
    elif choice == "2":
        attack_target()
    elif choice == "3":
        char = choose_character()
        char.use_potion()
    elif choice == "4":
        char = choose_character()
        char.train()
    elif choice == "5":
        char = choose_character()
        char.rest()
    elif choice == "6":
        char = choose_character()
        profile_editing_menu(char)

    choice = game_menu()

print()
print("Goodbye, thank you for playing!")
print()

# reflection questions

# 1. The name of my class is Character and the three variables that
# refer objects to created from it are nova, ember, and ash.
# 2. In nova.attack(ember), nova is self and ember is target.
# 3. Ash's health stays the same when Nova attacks Ember because Ash 
# was not target and was therefore not attacked.
# 4. If a character with 10 health takes 25 damage, they get knocked down
# and their health becomes 0, it doesn't go down less than 0.
# 5. After nova.change_name("Blaze"), the menu displays blaze because
# it is displaying the name of the character nova which has now become blaze.

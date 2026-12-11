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

def profile_editing_menu():
    print()
    print("=============== EDIT CHARACTER PROFILE ===============")
    print()
    print("1. Change name")
    print("2. Change role")
    print("3. Change attack power")
    print("4. Return to main menu")
    print()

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
        char = choose_character

    choice = game_menu()

print()
print("Goodbye, thank you for playing!")
print()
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

 


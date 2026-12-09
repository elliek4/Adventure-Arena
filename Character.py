# create class for character and its attributes
class Character:
    
    # constructor where variables are initalized
    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2
    
    # method to show characte's attributes
    def show_info(self):
        print()
        print(f"{self.name} | {self.role} | Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potions} ")
    
    # method to make character attack a target
    # subtracts character attack from target health
    # if target health becomes less than 0, sets health to 0
    # displays attacker's name, target's name, and target's remaining health
    def attack(self, target):
        print()

        if self.health == 0:
            print(f"{self.name} cannot attack!")
            print(f"{self.name} is knocked out!")
        elif target.health == 0:
            print(f"{self.name} cannot attack!")
            print(f"{target.name} has no health!")
        else:
            target.health = target.health - self.attack_power
            print(f"{self.name} attacked {target.name} dealing {self.attack_power} damage!")

            if target.health < 0:
                target.health = 0
            if target.health == 0:
                print()
                print(f"{self.name} knocked out {target.name}!")

            print(f"{target.name}'s remaining health: {target.health}")
            
    
    # method to make character use potion
    # adds 25 health to character when using potion
    # if target health is more than 100, sets health to 100
    # displays character's new health and remaining potions
    def use_potion(self):
        print()

        if self.health == 100:
            print("Cannot use potion!")
            print(f"{self.name}'s health is full!")
        elif self.potions == 0:
            print("Cannot use potion!")
            print("You have no potions!")
        elif self.health == 0:
            print("Cannot use potion!")
            print(f"{self.name} is knocked out!")
        else:
            self.potions = self.potions - 1
            self.health = self.health + 25
            if self.health > 100:
                self.health = 100
            print(f"{self.name}'s new health: {self.health}")
            print(f"Remaining potions: {self.potions}")
    
    # method to train character and increase attack power
    # increases character attack power by 5
    # displays character's new attack power, prevents from exceeding 50
    def train(self):
        print()

        if self.attack_power == 50:
            print(f"{self.name}'s attack power is maxed out!")
        elif self.health == 0:
            print(f"{self.name} is knocked out!")
            print("They need to rest before training.")
        else:
            self.attack_power = self.attack_power + 5
            if self.attack_power > 50:
                self.attack_power = 50
            print(f"{self.name}'s new attack power is {self.attack_power}!")
    
    # method to recover character's health
    # restores 30 health to character, accounts for maxed health
    def rest(self):
        print()

        if self.health == 100:
            print(f"{self.name}'s health is full!")
        else:
            self.health = self.health + 30
            if self.health > 100:
                self.health = 100
            print(f"{self.name} has rested!")
            print(f"{self.name}'s health is now {self.health}!")
    
    # method to update character's name
    # calls function from main class to get new name
    # validates name and updates character's name if not empty
    def change_name(self, new_name):
        print()

        name = new_name.strip()
        if name == "":
            print("Name cannot be empty!") 
            print()   
        else:
            self.name = name
        
        print(f"Character's name: {self.name}")
    
    # method to update character's role
    # calls function of asking user's role from main class
    # updates character role if valid role
    def change_role(self, new_role):
        print()

        role = new_role.strip()
        if role.lower() not in ["warrior", "mage", "archer"]:
            print("Not a valid role!")
            print()
        else:
            self.role = role
        
        print(f"{self.name}'s role: {self.role}")

    # method to update character's attack power
    # calls function from main class to get character's new attack power
    # updates attack power if between 1 & 50 inclusive
    def change_attack_power(self, new_power):
        print()

        attack_power = new_power
        if attack_power <= 50 and attack_power >= 1:
            self.attack_power = attack_power
        else:
            print("Not a valid attack power!")
            print()

        print(f"{self.name}'s attack power: {self.attack_power}")


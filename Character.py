# create class for character and its attributes
class Character:
    
    # constructor where variables are initalized
    def __init__(name, role, attack_power):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2
    
    # method to show characte's attributes
    def show_info(self):
        print()
        print(f"{name} | {role} | Health {health}/100 | Attack {attack_power} | Potions {potions} ")
    
    # method to make character attack a target
    # subtracts character attack from target health
    # if target health becomes less than 0, sets health to 0
    # displays attacker's name, target's name, and target's remaining health
    def attack(self, target):
        print()

        if self.health == 0:
            print("You cannot attack!")
            print("You are knocked out!")
        elif target.health == 0:
            print("You cannot attack!")
            print(f"Target has no health!")
        else:
            target.health = target.health - self.attack_power
            print(f"{self.name} attacked {target.name} dealing {attack_power} damage!")
            print(f"{target.name}'s remaining health: {target.health}")

            if target.health < 0:
                target.health = 0
            if target.health == 0:
                print()
                print(f"You knocked out {target.name}!")
            
    
    # method to make character use potion
    # adds 25 health to character when using potion
    # if target health is more than 100, sets health to 100
    # displays character's new health and remaining potions
    def use_potion(self):
        print()

        if self.health == 100:
            print("Cannot use potion!")
            print("Your character's health is full!")
        elif self.potions == 0:
            print("Cannot use potion!")
            print("You have no potions!")
        elif self.health == 0:
            print("Cannot use potion!")
            print("Your character is knocked out!")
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
            print("Your health is maxed out!")
        elif self.health == 0:
            print("Your character is knocked out!")
            print("They need to rest before training.")
        else:
            self.attack_power = self.attack_power + 5
            print(f"Your new attack power is {self.attack_power}!")
    
    # method to recover character's health
    def rest(self):
        pass
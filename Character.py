# Create charater base by making a class

class Character:

    # Create constructor to initialize variables to customize characters
    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role.lower()
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2

    # Shows the character's info
    def show_info(self):
        print(f"{self.name} | {self.role} | {self.health} | {self.attack_power} | {self.potions}")

    # Allows a character to attack a target
    def attack(self, target):       # Uses target object by using it as a parameter
        if self.health == 0:
            print(f"{self.name} is knocked out and needs to rest before attacking.")
            return

        if target.health == 0:
            print(f"{target.name} is already knocked out! {target.name} can't be attacked.")

        if target.health > 0:
            target.health -= self.attack_power

        if target.health < 0:
            target.health = 0

        print(f"{self.name} attacks {target.name} for {self.attack_power} damage")
        print(f"{target.name} has {target.health}/100 health remaining")

        if target.health == 0:
            print(f"{target.name} has been knocked out!")

    # Allows the character to gain health using a potion
    def use_potion(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and can't use a potion.")
        elif self.health == 100:
            print(f"{self.name} is at full health and doesn't need a potion.")
        elif self.potions == 0:
            print(f"{self.name} doesn't have any potions left. ")
        else:
            self.potions -= 1
            self.health += 25
            if self.health > 100:
                self.health = 100
            print(f"Health: {self.health}/100")
            print(f"Remaining Potions: {self.potions}")

    # Allows the character to gain attack power by training
    def train(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and needs to rest before training")
        else:
            self.attack_power += 5
            if self.attack_power > 50:
                self.attack_power = 50
            print(f"Attack Power: {self.attack_power}/50")

    # Allows the character to gain health by resting
    def rest(self):
        self.health += 30
        if self.health > 100:
            self.health = 100
        print(f"Health: {self.health}/100")

    # Allows the user to change a character's name
    def change_name(self, new_name):
        new_name = new_name.strip()
        
        if new_name == "":
            print("That's a blank name! Name not updated.")
            return False
        
        self.name = new_name
        print(f"Changed name to {self.name}")
        return True
    
    # Allows the user to change a character's role
    def change_role(self, new_role):
        new_role = new_role.strip().lower()

        if new_role not in ["warrior", "mage", "archer"]:
            print("That's not a role. Role not updated.")
            print("Choose warrior, mage, or archer.")
            return False
        
        self.role = new_role.lower().strip()
        print(f"Role changed to {self.role}")
        return True

    # Allows the user to change the character's attack power
    def change_attack_power(self, new_power):
        if new_power >= 1 and new_power <= 50:
            self.attack_power = new_power
        else:
            print("Invalid value! Attack power not updated.")
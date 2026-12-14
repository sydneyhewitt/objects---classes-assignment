from Character import Character

# Create characters(objects) using the Character class
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]

def view_characters():
    print("\nCHARACTERS:")

    x = 0

    for i in characters:
        x += 1
        print(f"{x}. ", end= " ")
        i.show_info()

def list_characters():

    x = 0

    for character in characters:
        x += 1
        print(f"{x}. ", character.name)

def attack_another_character():

    list_characters()

    attacker = int(input("Who's attacking?: "))

    while attacker not in range(1, len(characters) + 1):
        attacker = input(f"Error. Choose a number 1-{len(characters)}: ")

    list_characters()
    
    target = int(input("Who's the target?: "))

    while target not in range(1, len(characters) + 1):
        target = input(f"Error. Choose a number 1-{len(characters)}: ")

    while attacker == target:
        print("Error. The attacker can't be the same as the target.")

        list_characters()

        attacker = int(input("\nWho's attacking?: "))

        list_characters()

        target = int(input("Who's the target?: "))
    
    characters[attacker - 1].attack(characters[target - 1])

# Function to edit character
def edit_character(character):

    # List the choices
    print("\n EDIT CHARACTER PROFILE:") 
    print("\n 1. Change name")
    print("2. Change role")
    print("3. Change attack power")
    print("4. Return to main menu")
    choice = int(input("\nWhat would you like to edit? "))

    # Error message if not valid input
    while choice not in [1, 2, 3, 4]:
        print("Error.")
        return

    # if the user wants to change the name
    if choice == 1:
        name_edit = input(f"What would you like to change {character}'s name to?: ")
        character.change_name(name_edit)    # calling the method change_name of the Character class

    # if the user wants to change the role
    if choice == 2:
        print("\nCHOICES:")
        print("\n 1. Mage")
        print("2. Warrior")
        print("3. Archer")

        roles = ["Mage", "Warrior", "Archer"]

        role_edit = int(input(f"\nWhat would you like to change {character}'s role to?: "))
        character.change_role(roles[role_edit - 1])    # calling the method change_role of the Character class

    # if the user wants to change the poweer
    if choice == 3:
        power_change = int(input(f"What would you like to change {character}'s attack power to?: "))

        character.change_attack_power(power_change)     # calling the method change_attack_power of the Character class


running = True

while running:      # The main game loop using a while loop
    print("\nADVENTURE ARENA")
    print("\n1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")

    user = int(input("Choose a number 1-7: "))

    while user not in [1,2,3,4,5,6,7]:
        user = int(input("Invalid choice. Choose a number 1-7: "))

    if user == 1:
        view_characters()
    if user == 2:
        attack_another_character()
    if user == 3:
        list_characters()

        choice = int(input("Chose a character to use a potion: "))

        while choice not in range(1, len(characters) + 1):
            list_characters()
            choice = int(input("\nError. Choose a valid character from the list: "))

        characters[choice - 1].use_potion() # Subtract 1 to make sure you get the right character

    if user == 4:
        list_characters()

        choice = int(input("Chose a character to train: "))

        while choice not in range(1, len(characters) + 1):
            list_characters()
            choice = int(input("\nError. Choose a valid character from the list: "))

        characters[choice - 1].train()  # Subtract 1 to make sure you get the right character

    if user == 5:
        list_characters()

        choice = int(input("Chose a character to rest: "))

        while choice not in range(1, len(characters) + 1):
            list_characters()
            choice = int(input("\nError. Choose a valid character from the list: "))

        characters[choice].rest()

    if user == 6:

        list_characters() # list out the characters

        choice = int(input("Who would you like to edit?: ")) # ask the user what they would like to edit

        edit_character(characters[choice]) # calls the function to edit the character

        characters[choice].show_info # shows the changed info

    if user == 7:
        print("Thanks for playing!")
        running = False


# REFLECTION

#1. What is the name of your class? Which three variables refer to objects created from it?
# The name of my class is Character. Three variables that refer to objects created in my class are nova, ember, and ash.

#2. In nova.attack(ember), which object is self and which object is target?
# The self object is nova and the target object is ember.

#3. Why does Ash’s health stay the same when Nova attacks Ember?
# Ash's health stays the same because when using the attack method between nova and ember the method only changes the health of the target object which is ember.

#4. What happens if a character with 10 health takes 25 damage?
# If a character with 10 health takes 25 damage, the character would now have 0 health and be knocked out.

#5. After nova.change_name("Blaze"), why does the menu display Blaze even though the variable is still called nova?
# The variable is still called nova because it still refers to the same Character object. The menu displays Blaze because the Nova object was updated.
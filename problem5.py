# Muhammad Haroon Nasir
# 05/09/25

# Problem 5: A game where you can have weapons and weaknesses. A function implemented to see if you can complete certain tasks using your current arsenal

# Provided code
class character:

    def __init__(self, nickname, weapons, weaknesses):
        self.nickname = nickname
        self.weapons = weapons
        self.weaknesses = weaknesses

    def get_model(self):
        return self.nickname
    
    def get_year(self):
        return self.weapons
    
    def get_color(self):
        return self. weaknesses
    
    def profile(self):
        return self.nickname, self.weapons, self. weaknesses
    

# Function to check if a character can perform a task
def check_tasks(character):
    # Define tasks with required items and forbidden debuffs
    tasks = {
        "Climb a mountain": {
            "needed_items": ["rope", "coat", "first aid kit"],
            "forbidden_debuffs": ["slow"]
        },
        "Cook a meal": {
            "needed_items": ["pan", "groceries"],
            "forbidden_debuffs": ["small"]
        },
        "Write a book": {
            "needed_items": ["pen", "paper", "idea"],
            "forbidden_debuffs": ["confusion"]
        }
    }

    # Loop through each task
    for task_name, requirements in tasks.items():
        # Check if all required items are present
        has_items = all(item in character.weapons for item in requirements["needed_items"])
        # Check if any forbidden debuff is present
        has_no_debuffs = all(debuff not in character.weaknesses for debuff in requirements["forbidden_debuffs"])
        
        print(f"Task: {task_name}")
        if has_items:
            print(" - All required items are present.")
        else:
            missing_items = [item for item in requirements["needed_items"] if item not in character.weapons]
            print(f" - Missing items: {missing_items}")
        
        if has_no_debuffs:
            print(" - No forbidden debuffs.")
        else:
            forbidden = [debuff for debuff in requirements["forbidden_debuffs"] if debuff in character.weaknesses]
            print(f" - Forbidden debuffs present: {forbidden}")
        
        if has_items and has_no_debuffs:
            print(" => Task can be performed!\n")
        else:
            print(" => Task cannot be performed.\n")

    
# Create an instance of a player and print his qualities
player1 = character('','','')
player1.nickname = 'Dragon Slayer'
player1.weapons = ['pan', 'paper', 'idea', 'rope', 'groceries']
player1.weaknesses = ['slow']
for item in player1.weapons:
    print("Item: ", item)
for debuff in player1.weaknesses:
    print("Debuff: ", debuff)

# check if tasks can be completed
check_tasks(player1)
# Define armors, swords, healing potion, enemies, and rooms
armors = [
    {"id": "bone_mingan_armor", "name": "Bone Mingan Armor", "type": "armor",
     "description": "A strong armor made from the bones of mythical creatures. Increases health by 2x.",
     "multiplier": 2, "value": 50},
    {"id": "iron_altegin_armor", "name": "Iron Altegin Armor", "type": "armor",
     "description": "A heavy iron armor forged by the Altegin blacksmiths. Increases health by 4x.", "multiplier": 4,
     "value": 100},
    {"id": "tengris_spirit", "name": "Tengris Spirit", "type": "armor",
     "description": "A mystical armor imbued with the spirit of Tengris. Increases health by 6x.", "multiplier": 6,
     "value": 200}
]

swords = [
    {"id": "knights_sword", "name": "Knight's Sword", "type": "weapon",
     "description": "A sturdy sword used by knights. Increases base damage by 2x.", "multiplier": 2, "value": 100},
    {"id": "katana_sword", "name": "Katana", "type": "weapon",
     "description": "A sharp and agile sword. Increases base damage by 3x.", "multiplier": 3, "value": 150},
    {"id": "chinese_hook_sword", "name": "Chinese Hook Sword", "type": "weapon",
     "description": "An exotic sword with a unique design. Increases base damage by 3.4x.", "multiplier": 3.4,
     "value": 200},
    {"id": "afghan_charay_sword", "name": "Afghan Charay Sword", "type": "weapon",
     "description": "A renowned sword famous for its craftsmanship. Increases base damage by 4x.", "multiplier": 4,
     "value": 250}
]

healing_potion = {"id": "healing_potion", "name": "Healing Potion", "healing": 50}

enemies_data = {
    "goblin": {"name": "Goblin", "health": 50, "damage": 20},
    "orc": {"name": "Orc", "health": 100, "damage": 20}
}

rooms = {
    "previous_room": {"room_name": "Enchanted Forest", "enemy_ids": []},
    "current_room": {"room_name": "Dark Cave", "enemy_ids": ["goblin"]}
}


# Functions for managing inventory, equipping items, combat, moving between rooms, etc.
def equip_armor(player, armor_id):
    if armor_id in [armor["id"] for armor in armors] and armor_id in player["inventory"]:
        player["equipped_armors"].append(armor_id)
        player["inventory"].remove(armor_id)
        armor = next(armor for armor in armors if armor["id"] == armor_id)
        print(f"{armor['name']} has been equipped.")
    else:
        print("Armor is not in inventory.")


def remove_armor(player, armor_id):
    if armor_id in player["equipped_armors"]:
        player["equipped_armors"].remove(armor_id)
        player["inventory"].append(armor_id)
        armor = next(armor for armor in armors if armor["id"] == armor_id)
        print(f"{armor['name']} has been removed and added to inventory.")
    else:
        print("Armor is not equipped.")


def calculate_total_health(player):
    base_health = player["health"]
    total_health = base_health
    for armor_id in player["equipped_armors"]:
        armor = next(armor for armor in armors if armor["id"] == armor_id)
        total_health *= armor["multiplier"]
    return total_health



def choose_armor_to_equip(player):
    while True:
        print("\nAvailable armors in inventory:")
        available_armors = [armor for armor in armors if armor["id"] in player["inventory"]]

        if not available_armors:
            print("No armor available in inventory.")
            return

        for idx, armor in enumerate(available_armors):
            print(f"{idx + 1}. {armor['name']}")

        while True:
            try:
                choice = int(input("Enter the number of the armor you want to equip, or 0 to cancel: "))
                if 0 <= choice <= len(available_armors):
                    break
                else:
                    print("Invalid choice. Please enter a number within the range.")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        if choice == 0:
            print("Exiting inventory.")
            return

        armor = available_armors[choice - 1]

        while True:
            action_choice = input(f"Do you want to equip '{armor['name']}'? (yes/no): ").strip().lower()
            if action_choice in ["yes", "no"]:
                break
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")

        if action_choice == 'yes':
            equip_armor(player, armor["id"])
        else:
            print(f"'{armor['name']}' remains in the inventory.")

        continue_choice = input("Do you want to equip another armor? (yes/no): ").strip().lower()
        if continue_choice != 'yes':
            print("Exiting inventory.")
            break


def equip_sword(player, sword_id):
    if sword_id in [sword["id"] for sword in swords] and sword_id in player["inventory"]:
        player["equipped_sword"] = sword_id
        player["inventory"].remove(sword_id)
        sword = next(sword for sword in swords if sword["id"] == sword_id)
        print(f"{sword['name']} has been equipped.")
    else:
        print("Sword is not in inventory.")


def remove_sword(player):
    if player["equipped_sword"]:
        player["inventory"].append(player["equipped_sword"])
        sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
        print(f"{sword['name']} has been removed and added to inventory.")
        player["equipped_sword"] = None
    else:
        print("No sword is currently equipped.")


def calculate_total_damage(player):
    base_damage = player["damage"]
    if player["equipped_sword"]:
        sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
        multiplier = sword["multiplier"]
    else:
        multiplier = 1
    total_damage = base_damage * multiplier
    return total_damage


def choose_sword_to_equip(player):
    while True:
        print("\nAvailable swords in inventory:")
        available_swords = [sword for sword in swords if sword["id"] in player["inventory"]]

        if not available_swords:
            print("No sword available in inventory.")
            return

        for idx, sword in enumerate(available_swords):
            print(f"{idx + 1}. {sword['name']}")

        while True:
            try:
                choice = int(input("Enter the number of the sword you want to equip, or 0 to cancel: "))
                if 0 <= choice <= len(available_swords):
                    break
                else:
                    print("Invalid choice. Please enter a number within the range.")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        if choice == 0:
            print("Exiting inventory.")
            return

        sword = available_swords[choice - 1]

        while True:
            action_choice = input(f"Do you want to equip '{sword['name']}'? (yes/no): ").strip().lower()
            if action_choice in ["yes", "no"]:
                break
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")

        if action_choice == 'yes':
            equip_sword(player, sword["id"])
        else:
            print(f"'{sword['name']}' remains in the inventory.")

        continue_choice = input("Do you want to equip another sword? (yes/no): ").strip().lower()
        if continue_choice != 'yes':
            print("Exiting inventory.")
            break


def print_inventory_items(inventory):
    print("Inventory items:")
    for item in inventory:
        print(f" - {item}")


def use_healing_potion(player):
    potion_id = healing_potion["id"]
    if potion_id in player['inventory']:
        player['health'] += healing_potion["healing"]
        player['inventory'].remove(potion_id)
        print(f"You used a healing potion! Health after using healing potion: {player['health']}")
    else:
        print("No healing potion left in inventory!")


def get_item_description(item_id):
    for category in [armors, swords]:
        for item in category:
            if item["id"] == item_id:
                return item["description"]
    if item_id == healing_potion["id"]:
        return "A potion that heals 50 health points."
    return "Item description not found."


def manage_inventory(player):
    while True:
        print_inventory_items(player["inventory"])
        print(
            "Options: 'h' to use healing potion, 'a' to equip armor, 's' to equip sword, 'd' to check item description, any other key to exit inventory.")
        equip_choice = input("Choose an option: ").lower()

        if equip_choice == 'h':
            use_healing_potion(player)
        elif equip_choice == 'a':
            choose_armor_to_equip(player)
        elif equip_choice == 's':
            choose_sword_to_equip(player)
        elif equip_choice == 'd':
            item_id = input("Enter the item ID to view description: ").strip()
            description = get_item_description(item_id)
            print(f"Item Description: {description}")
        else:
            print("Exiting inventory.")
            break


def display_health_bar(current_hp, max_hp, bar_length=20):
    extra_hp = max(0, current_hp - max_hp)
    total_hp = max_hp + extra_hp
    health_ratio = min(current_hp, max_hp) / total_hp
    extra_ratio = extra_hp / total_hp
    filled_length = int(bar_length * health_ratio)
    extra_length = int(bar_length * extra_ratio)
    empty_length = bar_length - filled_length - extra_length

    bar = '▓' * filled_length + '▒' * extra_length + '-' * empty_length
    return f"[{bar}] {current_hp}/{max_hp} (+{extra_hp})"


def start_combat(player, current_room):
    if not current_room['enemy_ids']:
        print("There are no enemies in this room.")
        return False

    enemy_id = current_room['enemy_ids'][0]
    enemy = enemies_data[enemy_id]
    print(f"You have encountered a {enemy['name']}.")
    initial_choice = input("Do you want to engage the enemy? (yes/no): ").lower()

    while initial_choice not in ['yes', 'no']:
        initial_choice = input("Invalid input. Do you want to engage the enemy? (yes/no): ").lower()

    if initial_choice == 'no':
        print("You chose to retreat to the previous room.")
        return False

    while True:
        print("\n--- Combat Status ---")
        print(f"{player['name']}'s Health: {display_health_bar(calculate_total_health(player),100)}")
        print(f"{enemy['name']}'s Health: {display_health_bar(enemy['health'],50)}\n")

        action = input("Do you want to 'attack', 'retreat' or type 'i' to open inventory?: ").lower()

        while action not in ['attack', 'retreat', 'i']:
            action = input("Invalid input. Do you want to 'attack', 'retreat' or type 'i' to open inventory?: ").lower()

        if action == 'retreat':
            print("You chose to retreat to the previous room.")
            return False

        if action == 'i':
            manage_inventory(player)
            continue

        if action == 'attack':
            damage_dealt = calculate_total_damage(player)
            enemy["health"] -= damage_dealt
            print(f"You dealt {damage_dealt} damage to {enemy['name']}!")

            if enemy["health"] <= 0:
                print("You have won against this foe.")
                current_room['enemy_ids'].remove(enemy_id)
                return True

            player["health"] -= enemy["damage"]
            print(f"The {enemy['name']} dealt {enemy['damage']} damage to you!")

            if calculate_total_health(player) <= 0:
                print("You have lost the battle but not the war.")
                print("You have lost, you can retry now or return to fight later with a better sword and armor.")
                return False


def move_to_previous_room(player, rooms, previous_room_name):
    if previous_room_name:
        previous_room = rooms[previous_room_name]
        print(f"You retreated from the current room and returned to '{previous_room['room_name']}'.")
        return previous_room_name
    else:
        print("There is no previous room to retreat to.")
        return None


def main_game_loop(player, rooms):
    # Set the initial room
    current_room_name = "current_room"
    current_room = rooms[current_room_name]

    while True:
        # Prompting the player for an action
        action = input(
            "Type 'i' to open inventory, 'c' to start combat, 'm' to move, 'd' to describe an item, or 'q' to quit the game: ").lower()

        if action == 'i':
            # Manage inventory
            manage_inventory(player)
        elif action == 'c':
            # Start combat in the current room
            combat_result = start_combat(player, current_room)
            print(f"Combat result: {'Victory' if combat_result else 'Defeat'}")
        elif action == 'm':
            # Move to the previous room
            previous_room_name = move_to_previous_room(player, rooms, "previous_room")
            current_room_name = previous_room_name if previous_room_name else current_room_name
            current_room = rooms.get(current_room_name, current_room)
            print(f"Moved to previous room: {previous_room_name}")
        elif action == 'd':
            # Describe an item
            item_id = input("Enter the item ID to view description: ").strip()
            description = get_item_description(item_id)
            print(f"Item Description: {description}")
        elif action == 'q':
            # Quit the game
            print("Thank you for playing! Exiting game.")
            break
        else:
            # Handle invalid inputs
            print("Invalid input. Please enter 'i', 'c', 'm', 'd', or 'q'.")


# Example usage
player = {
    "name": "Hero",
    "health": 100,
    "damage": 10,
    "inventory": ["bone_mingan_armor", "iron_altegin_armor", "knights_sword", "katana_sword", "healing_potion",
                  "healing_potion"],  # Include healing potions in inventory
    "equipped_armors": [],
    "equipped_sword": None
}

# Start the main game loop
main_game_loop(player, rooms)

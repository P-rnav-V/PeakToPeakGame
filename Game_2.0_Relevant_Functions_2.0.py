# Define data structures for the game
# swords = [
#     {"id": "katana_sword", "name": "Katana", "multiplier": 1.5},
#     {"id": "heirloom_sword", "name": "Heirloom Sword", "multiplier": 2.0},
# ]
# armors = [
#     {"id": "iron_altegin_armor", "name": "Iron Altegin Armor", "multiplier": 1.2},
#     {"id": "armor_bone_mingan", "name": "Bone Mingan Armor", "multiplier": 1.3},
# ]
# healing_potion = {"id": "healing_potion", "name": "Healing Potion", "healing": 50}
#
# slaver_town_npc = [
#     {"id": "npc_Noble_slaver", "name": "Accadian Noble", "title": "Wealthy Slaver", "description": "...",
#      "dialogue_id": "dialogue_noble_slaver", "inventory": [], "quest_id": "quest_bounty_ghost",
#      "location_id": "room_nobles_house"},
#     {"id": "npc_elven_mage", "name": "Greta North heart", "title": "Elven Mage", "description": "...",
#      "dialogue_id": "dialogue_elven_mage", "inventory": ["healing_potion", "healing_potion"],
#      "quest_id": "quest_elven_herbs", "location_id": "room_elven_mage_tower"},
#     {"id": "npc_subutai", "name": "Subutai Sibir", "title": "Blacksmith", "description": "...",
#      "dialogue_id": "dialogue_subutai", "inventory": ["katana_sword", "iron_altegin_armor", "healing_potion"],
#      "quest_id": "quest_father_sword", "location_id": "room_blacksmith"},
#     {"id": "npc_captured_slave", "name": "Temujin", "title": "Captured Slave", "description": "...",
#      "dialogue_id": "dialogue_temujin", "inventory": [], "quest_id": "quest_dungeon",
#      "location_id": "room_thiefs_layer"},
#     {"id": "npc_borte", "name": "Borte Khatun", "title": "Ongirrat Clan Princess", "description": "...",
#      "dialogue_id": "dialogue_borte", "inventory": [], "quest_id": "", "location_id": "room_dungeon"},
# ]
# locations = [
#     {"id": "room_slaver_market", "name": "Karakorum Central Slaver Market", "description": "...",
#      "directions": {"north": "room_nobles_house", "west": "room_dungeon", "east": "room_military_barracks",
#                     "south": "Mist zone 2"}},
#     {"id": "room_nobles_house", "name": "Nobles House", "description": "...",
#      "directions": {"north": "room_outer_courtyard", "south": "room_slaver_market", "east": "room_blacksmith",
#                     "west": "room_haunted_mansion"}, "items": ["healing_potion"]},
#     {"id": "room_haunted_mansion", "name": "Haunted Mansion", "description": "...",
#      "directions": {"east": "room_nobles_house", "north": "room_kitchen"}},
#     {"id": "room_kitchen", "name": "Kitchen", "description": "...", "directions": {"south": "room_haunted_mansion"}},
#     {"id": "room_blacksmith", "name": "Blacksmith", "description": "...", "directions": {"west": "room_nobles_house"}},
#     {"id": "room_outer_courtyard", "name": "Town Outer Courtyard", "description": "...",
#      "directions": {"north": "Mist zone 3", "south": "room_nobles_house", "east": "room_thiefs_layer",
#                     "west": "room_elven_mage_tower"}},
#     {"id": "room_thiefs_layer", "name": "Thief's Layer", "description": "...",
#      "directions": {"west": "room_outer_courtyard"}, "items": ["elven_herbs"]},
#     {"id": "room_elven_mage_tower", "name": "Elven Mage's Tower", "description": "...",
#      "directions": {"east": "room_outer_courtyard"}, "items": ["healing_potion"]},
#     {"id": "room_dungeon", "name": "Dungeon", "description": "...", "directions": {"east": "room_slaver_market"},
#      "items": ["armor_bone_mingan"]},
#     {"id": "room_military_barracks", "name": "Town Military Barracks", "description": "...",
#      "directions": {"west": "room_slaver_market"}, "items": ["heirloom_sword"]},
# ]
# #
# location_id = {loc["name"]: loc["id"] for loc in locations}
#
#
# # Define NPC interaction functions
# def get_npc_by_location(location_id):
#     return [npc for npc in slaver_town_npc if npc["location_id"] == location_id]
#
#
# def interact_with_npcs_in_room(player, current_room_id):
#     npcs = get_npc_by_location(current_room_id)
#     if npcs:
#         for npc in npcs:
#             print(f"NPC: {npc['name']} - {npc['title']}\nDescription: {npc['description']}\n")
#             action = input(f"Do you want to talk with {npc['name']}? (yes/no): ").strip().lower()
#             if action == 'yes':
#                 conduct_trade(player, npc)
#     else:
#         print("There are no NPCs in this room.")
#
#
# def conduct_trade(player, npc):
#     print(f"\n{npc['name']} says: {'[Some Dialogue]'}\n")
#     while True:
#         print("Trader's inventory:")
#         inventory_empty = True
#         for idx, item_id in enumerate(npc["inventory"]):
#             item_details = next((sword for sword in swords if sword["id"] == item_id), None)
#             item_details = item_details or next((armor for armor in armors if armor["id"] == item_id), None)
#             item_details = item_details or (healing_potion if item_id == healing_potion["id"] else None)
#
#             if item_details:
#                 inventory_empty = False
#                 print(f"{idx + 1}. {item_details['name']} - {item_details['description']}")
#
#         if inventory_empty:
#             print("This trader has nothing to sell.")
#             break
#
#         choice = input("Enter the number of the item you want to buy, or type 'exit' to stop trading: ").strip().lower()
#         if choice == 'exit':
#             print("Exiting trade.")
#             break
#
#         try:
#             choice = int(choice) - 1
#             if 0 <= choice < len(npc["inventory"]):
#                 item_id = npc["inventory"][choice]
#                 buy_item(player, item_id, npc)
#             else:
#                 print("Invalid choice. Please enter a number within the range.")
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#
#
# def buy_item(player, item_id, npc):
#     item_details = next((sword for sword in swords if sword["id"] == item_id), None)
#     item_details = item_details or next((armor for armor in armors if armor["id"] == item_id), None)
#     item_details = item_details or (healing_potion if item_id == healing_potion["id"])
#
#     if item_details:
#         item_value = item_details.get("value", 0)
#         if player["gold"] >= item_value:
#             player["inventory"].append(item_id)
#             player["gold"] -= item_value
#             npc["inventory"].remove(item_id)
#             print(f"You bought {item_details['name']} for {item_value} gold. Your remaining gold: {player['gold']}.")
#         else:
#             print("You don't have enough gold to buy this item.")
#     else:
#         print("Item not found!")
#
#
# # Define player equipment and combat functions
# def equip_armor(player, armor_id):
#     if armor_id in [armor["id"] for armor in armors] and armor_id in player["inventory"]:
#         player["equipped_armors"].append(armor_id)
#         player["inventory"].remove(armor_id)
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         print(f"{armor['name']} has been equipped.")
#     else:
#         print("Armor is not in inventory.")
#
#
# def remove_armor(player, armor_id):
#     if armor_id in player["equipped_armors"]:
#         player["equipped_armors"].remove(armor_id)
#         player["inventory"].append(armor_id)
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         print(f"{armor['name']} has been removed and added to inventory.")
#     else:
#         print("Armor is not equipped.")
#
#
# def calculate_total_health(player):
#     base_health = player["health"]
#     total_health = base_health
#     for armor_id in player["equipped_armors"]:
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         total_health *= armor["multiplier"]
#     return total_health
#
#
# def choose_armor_to_equip(player):
#     while True:
#         print("\nAvailable armors in inventory:")
#         available_armors = [armor for armor in armors if armor["id"] in player["inventory"]]
#         if not available_armors:
#             print("No armor available in inventory.")
#             return
#         for idx, armor in enumerate(available_armors):
#             print(f"{idx + 1}. {armor['name']}")
#         choice = input("Enter the number of the armor you want to equip, or 0 to cancel: ").strip()
#         if choice == '0':
#             print("Exiting inventory.")
#             return
#         try:
#             choice = int(choice) - 1
#             if 0 <= choice < len(available_armors):
#                 armor = available_armors[choice]
#                 equip_armor(player, armor["id"])
#             else:
#                 print("Invalid choice. Please enter a number within the range.")
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#         if input("Do you want to equip another armor? (yes/no): ").strip().lower() != 'yes':
#             break
#
#
# def equip_sword(player, sword_id):
#     if sword_id in [sword["id"] for sword in swords] and sword_id in player["inventory"]:
#         player["equipped_sword"] = sword_id
#         player["inventory"].remove(sword_id)
#         sword = next(sword for sword in swords if sword["id"] == sword_id)
#         print(f"{sword['name']} has been equipped.")
#     else:
#         print("Sword is not in inventory.")
#
#
# def remove_sword(player):
#     if player["equipped_sword"]:
#         player["inventory"].append(player["equipped_sword"])
#         sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
#         print(f"{sword['name']} has been removed and added to inventory.")
#         player["equipped_sword"] = None
#     else:
#         print("No sword is currently equipped.")
#
#
# def calculate_total_damage(player):
#     base_damage = player["damage"]
#     if player["equipped_sword"]:
#         sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
#         multiplier = sword["multiplier"]
#     else:
#         multiplier = 1
#     total_damage = base_damage * multiplier
#     return total_damage
#
#
# def choose_sword_to_equip(player):
#     while True:
#         print("\nAvailable swords in inventory:")
#         available_swords = [sword for sword in swords if sword["id"] in player["inventory"]]
#         if not available_swords:
#             print("No sword available in inventory.")
#             return
#         for idx, sword in enumerate(available_swords):
#             print(f"{idx + 1}. {sword['name']}")
#         choice = input("Enter the number of the sword you want to equip, or 0 to cancel: ").strip()
#         if choice == '0':
#             print("Exiting inventory.")
#             return
#         try:
#             choice = int(choice) - 1
#             if 0 <= choice < len(available_swords):
#                 sword = available_swords[choice]
#                 equip_sword(player, sword["id"])
#             else:
#                 print("Invalid choice. Please enter a number within the range.")
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#         if input("Do you want to equip another sword? (yes/no): ").strip().lower() != 'yes':
#             break
#
#
# def print_inventory_items(inventory):
#     print("Inventory items:")
#     for item in inventory:
#         print(f" - {item}")
#
#
# def use_healing_potion(player):
#     potion_id = healing_potion["id"]
#     if potion_id in player['inventory']:
#         player['health'] += healing_potion["healing"]
#         player['inventory'].remove(potion_id)
#         print(f"You used a healing potion! Health after using healing potion: {player['health']}")
#     else:
#         print("No healing potion left in inventory!")
#
#
# def get_item_description(item_id):
#     for category in [armors, swords]:
#         for item in category:
#             if item["id"] == item_id:
#                 return item["description"]
#     if item_id == healing_potion["id"]:
#         return "A potion that heals 50 health points."
#     return "Item description not found."
#
#
# def manage_inventory(player):
#     while True:
#         print_inventory_items(player["inventory"])
#         print(
#             "Options: 'h' to use healing potion, 'a' to equip armor, 's' to equip sword, 'd' to check item description, any other key to exit inventory.")
#         equip_choice = input("Choose an option: ").lower()
#         if equip_choice == 'h':
#             use_healing_potion(player)
#         elif equip_choice == 'a':
#             choose_armor_to_equip(player)
#         elif equip_choice == 's':
#             choose_sword_to_equip(player)
#         elif equip_choice == 'd':
#             item_id = input("Enter the item ID to view description: ").strip()
#             description = get_item_description(item_id)
#             print(f"Item Description: {description}")
#         else:
#             print("Exiting inventory.")
#             break
#
#
# enemies_data = {
#     "enemy_1": {"name": "Goblin", "health": 30, "damage": 5},
# }
#
#
# def start_combat(player, current_room):
#     if not current_room.get('enemy_ids'):
#         print("There are no enemies in this room.")
#         return False
#
#     enemy_id = current_room['enemy_ids'][0]
#     enemy = enemies_data[enemy_id]
#     print(f"You've encountered a {enemy['name']}.")
#     initial_choice = input("Do you want to engage the enemy? (yes/no): ").lower()
#     while initial_choice not in ['yes', 'no']:
#         initial_choice = input("Invalid input. Do you want to engage the enemy? (yes/no): ").lower()
#
#     if initial_choice == 'no':
#         print("You chose to retreat to the previous room.")
#         return False
#
#     while True:
#         print("\n--- Combat Status ---")
#         print(f"{player['name']}'s Health: {calculate_total_health(player)}")
#         print(f"{enemy['name']}'s Health: {enemy['health']}\n")
#
#         action = input("Do you want to 'attack', 'retreat' or 'i' to open inventory?: ").lower()
#         while action not in ['attack', 'retreat', 'i']:
#             action = input("Invalid input. Do you want to 'attack', 'retreat' or 'i' to open inventory?: ").lower()
#
#         if action == 'retreat':
#             print("You chose to retreat to the previous room.")
#             return False
#
#         if action == 'i':
#             manage_inventory(player)
#             continue
#
#         if action == 'attack':
#             damage_dealt = calculate_total_damage(player)
#             enemy["health"] -= damage_dealt
#             print(f"You dealt {damage_dealt} damage to {enemy['name']}!")
#
#             if enemy["health"] <= 0:
#                 print("You have won against this foe.")
#                 current_room['enemy_ids'].remove(enemy_id)
#                 return True
#
#             player["health"] -= enemy["damage"]
#             print(f"The {enemy['name']} dealt {enemy['damage']} damage to you!")
#
#             if calculate_total_health(player) <= 0:
#                 print("You have lost the battle but not the war.")
#                 print("You can retry now or return to fight later with better sword and armor.")
#                 return False
#
#
# def move_to_previous_room(player, rooms, previous_room_name):
#     if previous_room_name:
#         previous_room = rooms[previous_room_name]
#         print(f"You retreated from the current room and returned to '{previous_room['room_name']}'.")
#         return previous_room_name
#     else:
#         print("There is no previous room to retreat to.")
#         return None
#
# def main_game_loop():
#     player = {
#         "name": "Archer",
#         "health": 70,
#         "base_health": 100,
#         "damage": 10,
#         "inventory": ["healing_potion", "katana_sword", "iron_altegin_armor"],
#         "equipped_sword": None,
#         "equipped_armors": [],
#         "gold": 500
#     }
#     current_location_id = "room_slaver_market"
#     current_room = next((room for room in locations if room["id"] == current_location_id), None)
#
#     if not current_room:
#         print(f"Room '{current_location_id}' not found!")
#         return
#
#     print("Welcome to the Game!")
#
#     previous_room_name = None
#
#     while True:
#         print(f"\nYou are now in: {current_room['name']}")
#         print(f"Player's current health: {calculate_total_health(player)}")
#         allowed_actions = ['fight', 'shop', 'items', 'inventory', 'move', 'stats', 'quit']
#         action = input(
#             f"Choose an action: {', '.join(f'\'{action}\'' for action in allowed_actions)}: ").strip().lower()
#
#         if action not in allowed_actions:
#             print("Invalid action. Please choose a valid action.")
#             continue
#
# Define the item dictionaries
heirloom_sword = {
    "id": "heirloom_sword",
    "name": "Heirloom Sword",
    "type": "weapon",
    "description": "A sturdy iron sword gifted to Subutai by his father.",
    "damage": 10,
    "value": 50
}

elven_herbs = {
    "id": "elven_herbs",
    "name": "Batch of Elven Herbs",
    "type": "herbs",
    "description": "A batch of Elven herbs, probably stolen from an elven caravan coming south from the Northern Boreal forests.",
    "value": 100
}

healing_potion = {
    "id": "healing_potion",
    "name": "Healing Potion",
    "type": "consumable",
    "description": "An elven healing potion with remarkable regeneration properties.",
    "healing": 20,
    "value": 10
}

armors = [
    {
        "id": "bone_mingan_armor",
        "name": "Bone Mingan Armour",
        "type": "armor",
        "description": "A strong armor made from the bones of mythical creatures. Increases health by 2x.",
        "multiplier": 2,
        "value": 50
    },
    {
        "id": "iron_altegin_armor",
        "name": "Iron Altegin Armour",
        "type": "armor",
        "description": "A heavy iron armor forged by the Altegin blacksmiths. Increases health by 4x.",
        "multiplier": 4,
        "value": 100
    },
    {
        "id": "tengris_spirit",
        "name": "Tengris Spirit",
        "type": "armor",
        "description": "A mystical armor imbued with the spirit of Tengris. Increases health by 6x.",
        "multiplier": 6,
        "value": 200
    }
]

swords = [
    {
        "id": "knights_sword",
        "name": "Knight's Sword",
        "type": "weapon",
        "description": "A sturdy sword used by knights. Increases base damage by 2x.",
        "multiplier": 2,
        "value": 100
    },
    {
        "id": "katana_sword",
        "name": "Katana",
        "type": "weapon",
        "description": "A sharp and agile sword. Increases base damage by 3x.",
        "multiplier": 3,
        "value": 150
    },
    {
        "id": "chinese_hook_sword",
        "name": "Chinese Hook Sword",
        "type": "weapon",
        "description": "An exotic sword with a unique design. Increases base damage by 3.4x.",
        "multiplier": 3.4,
        "value": 200
    },
    {
        "id": "afghan_charay_sword",
        "name": "Afghan Charay Sword",
        "type": "weapon",
        "description": "A renowned sword famous for its craftsmanship. Increases base damage by 4x.",
        "multiplier": 4,
        "value": 250
    }
]

# Combining all items into one dictionary for easy access
items = {
    "heirloom_sword": heirloom_sword,
    "elven_herbs": elven_herbs,
    "healing_potion": healing_potion
}

# Add armors and swords to the items dictionary
for armor in armors:
    items[armor["id"]] = armor
for sword in swords:
    items[sword["id"]] = sword

# Sample dialogues for reference
Slaver_Town_Dialogues = {
    "dialogue_subutai": {
        "greeting": "Welcome, traveler! Looking to buy some high-quality weapons and armor?",
    },
    "dialogue_elven_mage": {
        "greeting": "Greetings, friend. How can I assist you with my magic potions today?",
    },
    # Add other dialogues as needed...
}

# Sample NPC and room data for testing
npc_subutai = {
    "id": "npc_subutai",
    "name": "Subutai Sibir",
    "title": "Blacksmith",
    "description": "A nomadic warrior turned blacksmith, Subutai can fill your ears with tales of his exploits in distant lands. This explains why he's one of the best traders in town, possessing swords and armor from different parts of the world.",
    "dialogue_id": "dialogue_subutai",
    "inventory": ["katana_sword", "iron_altegin_armor", "healing_potion"],
    "quest_id": "quest_father_sword",
    "location_id": "room_blacksmith"
}

rooms = {
    "current_room": {
        "npcs": [npc_subutai]
    },
    "previous_room": {
        "npcs": [
            # Add NPCs for a previous room if needed
        ]
    }
    # Define additional rooms as needed
}

player = {
    "gold": 300,
    "inventory": []
}


def display_room_info(room):
    """
    This function displays information about the room the player has entered,
    including any NPCs present.

    Args:
    room (dict): The dictionary containing room details.
    """
    if room.get("npcs"):
        for npc in room["npcs"]:
            print(f"There is an NPC here: {npc['name']} - {npc['title']}")


def find_npc_by_id(room, npc_id):
    """
    This function finds an NPC by their ID in the given room.

    Args:
    room (dict): The dictionary containing room details.
    npc_id (str): The ID of the NPC to be found.

    Returns:
    dict: The NPC details if found, else None.
    """
    for npc in room.get("npcs", []):
        if npc["id"] == npc_id:
            return npc
    return None


def interact_with_npc_prompt(player, npc):
    """
    This function prompts the player to choose whether or not to interact with the NPC.

    Args:
    player (dict): The dictionary containing player's attributes.
    npc (dict): The dictionary containing NPC's details.
    """
    while True:
        interact_choice = input(f"Do you want to interact with {npc['name']}? (y/n): ").strip().lower()
        if interact_choice == 'y':
            choose_item_to_buy(player, npc)
            break
        elif interact_choice == 'n':
            print("You chose not to interact with the NPC.")
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")


# def choose_item_to_buy(player, npc):
#     """
#     This function allows the player to choose an item to buy from the NPC's inventory.
#
#     Args:
#     player (dict): The dictionary containing player's attributes.
#     npc (dict): The dictionary containing NPC's details.
#     """
#     while True:
#         interact_with_npc(player, npc)
#         choice = input("Enter the item ID you want to buy, or '0' to cancel: ").strip()
#
#         if choice == '0':
#             print("Purchase canceled.")
#             break
#
#         if choice not in npc["inventory"]:
#             print("Invalid item ID. Please, try again.")
#             continue
#
#         try:
#             quantity = int(input("Enter the quantity you want to buy (only 1 available): "))
#             if quantity != 1:
#                 print("Invalid quantity. Only 1 available.")
#                 continue
#         except ValueError:
#             print("Invalid input. Quantity should be a number.")
#             continue
#
#         if buy_item(player, npc, choice, quantity):
#             print("Purchase successful!")
#         else:
#             print("Purchase failed.")
#
#         continue_shopping = input("Do you want to buy another item? (y/n): ").strip().lower()
#         if continue_shopping != 'y':
#             break
#
#     print(f"Player's inventory after purchase: {player['inventory']}")
#     print(f"NPC's inventory after purchase: {npc['inventory']}")
#     print(f"Player's remaining gold: {player['gold']}")
def choose_item_to_buy(player, npc):
    """
    This function allows the player to choose an item to buy from the NPC's inventory.

    Args:
    player (dict): The dictionary containing player's attributes.
    npc (dict): The dictionary containing NPC's details.
    """
    while True:
        interact_with_npc(player, npc)
        choice = input("Enter the item ID you want to buy, or '0' to cancel and return to the game: ").strip()

        if choice == '0':
            print("Exiting shop and returning to the game.")
            return

        if choice not in npc["inventory"]:
            print("Invalid item ID. Please, try again.")
            continue

        try:
            quantity = int(input("Enter the quantity you want to buy (only 1 available): "))
            if quantity != 1:
                print("Invalid quantity. Only 1 available.")
                continue
        except ValueError:
            print("Invalid input. Quantity should be a number.")
            continue

        if buy_item(player, npc, choice, quantity):
            print("Purchase successful!")
        else:
            print("Purchase failed.")

        continue_shopping = input("Do you want to buy another item? (y/n): ").strip().lower()
        if continue_shopping != 'y':
            print("Exiting shop and returning to the game.")
            return

    print(f"Player's inventory after purchase: {player['inventory']}")
    print(f"NPC's inventory after purchase: {npc['inventory']}")
    print(f"Player's remaining gold: {player['gold']}")


def interact_with_npc(player, npc):
    """
    This function handles the interaction between a player and an NPC, including dialogue and item listing.

    Args:
    player (dict): The dictionary containing player's attributes.
    npc (dict): The dictionary containing NPC's details.

    Returns:
    None
    """
    print(Slaver_Town_Dialogues[npc["dialogue_id"]]["greeting"])

    if npc["inventory"]:
        print("Items for sale:")
        for item_id in npc["inventory"]:
            item_details = items[item_id]
            # Assuming default quantity as 1 for this example as inventory doesn't contain quantity information
            print(f"{item_details['id']}: {item_details['name']} (Quantity: 1, Price: {item_details['value']} gold)")
    else:
        print("No items available for sale.")


def buy_item(player, npc, item_id, quantity):
    """
    This function allows a player to buy an item from an NPC.

    Args:
    player (dict): The dictionary containing player's attributes.
    npc (dict): The dictionary containing NPC's details.
    item_id (str): The ID of the item to be bought.
    quantity (int): The quantity of the item to be bought.

    Returns:
    bool: True if the item purchase was successful, False otherwise.
    """
    item_price = items[item_id]["value"]
    total_price = item_price * quantity

    # Check if NPC has the item and whether the quantity is sufficient
    if item_id in npc["inventory"]:
        # Assuming default quantity as 1 for each item in inventory
        if quantity > 1:
            print("NPC does not have enough quantity.")
            return False
        if player["gold"] < total_price:
            print("Player does not have enough gold.")
            return False

        # Update player inventory
        player["gold"] -= total_price
        player["inventory"].append({"item_id": item_id, "quantity": quantity})

        # Update NPC inventory
        npc["inventory"].remove(item_id)

        print(f"Player bought {quantity} of {items[item_id]['name']}(s) for {total_price} gold.")
        return True

    print("Item not found in NPC's inventory.")
    return False


# Test the NPC functions
current_room = rooms["current_room"]
display_room_info(current_room)

# Assuming player wants to interact with the first NPC in the current room
if current_room.get("npcs"):
    npc_id = current_room["npcs"][0]["id"]
    npc = find_npc_by_id(current_room, npc_id)
    if npc:
        interact_with_npc_prompt(player, npc)

#         if action == "fight":
#             start_combat(player, current_room)
#         elif action == "shop":
#             interact_with_npcs_in_room(player, current_location_id)
#         elif action == "items":
#             print("No item picking logic has been implemented yet.")
#         elif action == "inventory":
#             manage_inventory(player)
#         elif action == "move":
#             directions = current_room.get("directions", {})
#             if not directions:
#                 print("There are no directions to move from here.")
#                 continue
#
#             for direction, room_id in directions.items():
#                 room_name = next((loc["name"] for loc in locations if loc["id"] == room_id), None)
#                 if room_name:
#                     print(f"{direction.capitalize()} to {room_name}")
#
#             move_direction = input("Choose a direction to move: ").strip().lower()
#             if move_direction in directions:
#                 previous_room_name = current_room['name']
#                 current_location_id = directions[move_direction]
#                 current_room = next((room for room in locations if room["id"] == current_location_id), None)
#                 if not current_room:
#                     print(f"Room '{current_location_id}' not found!")
#                     current_room = next((room for room in locations if room["name"] == previous_room_name), None)
#                 else:
#                     print(f"You moved {move_direction} to {current_room['name']}.")
#             else:
#                 print("Invalid direction. Please choose a valid direction.")
#         elif action == "stats":
#             print("\nPlayer's Stats:")
#             print(f"Name: {player['name']}")
#             print(f"Health: {calculate_total_health(player)}")
#             print(f"Damage: {calculate_total_damage(player)}")
#             print(f"Gold: {player['gold']}")
#             print("Inventory:", ", ".join(player["inventory"]))
#             print("Equipped Sword:", player["equipped_sword"])
#             print("Equipped Armors:", ", ".join(player["equipped_armors"]))
#         elif action == "quit":
#             print("Thank you for playing! Goodbye.")
#             break
#
#
# if __name__ == "__main__":
#     main_game_loop()
#
#
# # # Define data structures for the game
# # swords = [
# #     {"id": "katana_sword", "name": "Katana", "multiplier": 1.5},
# #     {"id": "heirloom_sword", "name": "Heirloom Sword", "multiplier": 2.0},
# # ]
# # armors = [
# #     {"id": "iron_altegin_armor", "name": "Iron Altegin Armor", "multiplier": 1.2},
# #     {"id": "armor_bone_mingan", "name": "Bone Mingan Armor", "multiplier": 1.3},
# ]
# healing_potion = {"id": "healing_potion", "name": "Healing Potion", "healing": 50}
#
# slaver_town_npc = [
#     {"id": "npc_Noble_slaver", "name": "Accadian Noble", "title": "Wealthy Slaver", "description": "...",
#      "dialogue_id": "dialogue_noble_slaver", "inventory": [], "quest_id": "quest_bounty_ghost",
#      "location_id": "room_nobles_house"},
#     {"id": "npc_elven_mage", "name": "Greta North heart", "title": "Elven Mage", "description": "...",
#      "dialogue_id": "dialogue_elven_mage", "inventory": ["healing_potion", "healing_potion"],
#      "quest_id": "quest_elven_herbs", "location_id": "room_elven_mage_tower"},
#     {"id": "npc_subutai", "name": "Subutai Sibir", "title": "Blacksmith", "description": "...",
#      "dialogue_id": "dialogue_subutai", "inventory": ["katana_sword", "iron_altegin_armor", "healing_potion"],
#      "quest_id": "quest_father_sword", "location_id": "room_blacksmith"},
#     {"id": "npc_captured_slave", "name": "Temujin", "title": "Captured Slave", "description": "...",
#      "dialogue_id": "dialogue_temujin", "inventory": [], "quest_id": "quest_dungeon",
#      "location_id": "room_thiefs_layer"},
#     {"id": "npc_borte", "name": "Borte Khatun", "title": "Ongirrat Clan Princess", "description": "...",
#      "dialogue_id": "dialogue_borte", "inventory": [], "quest_id": "", "location_id": "room_dungeon"},
# ]
# locations = [
#     {"id": "room_slaver_market", "name": "Karakorum Central Slaver Market", "description": "...",
#      "directions": {"north": "room_nobles_house", "west": "room_dungeon", "east": "room_military_barracks",
#                     "south": "Mist zone 2"}},
#     {"id": "room_nobles_house", "name": "Nobles House", "description": "...",
#      "directions": {"north": "room_outer_courtyard", "south": "room_slaver_market", "east": "room_blacksmith",
#                     "west": "room_haunted_mansion"}, "items": ["healing_potion"]},
#     {"id": "room_haunted_mansion", "name": "Haunted Mansion", "description": "...",
#      "directions": {"east": "room_nobles_house", "north": "room_kitchen"}},
#     {"id": "room_kitchen", "name": "Kitchen", "description": "...", "directions": {"south": "room_haunted_mansion"}},
#     {"id": "room_blacksmith", "name": "Blacksmith", "description": "...", "directions": {"west": "room_nobles_house"}},
#     {"id": "room_outer_courtyard", "name": "Town Outer Courtyard", "description": "...",
#      "directions": {"north": "Mist zone 3", "south": "room_nobles_house", "east": "room_thiefs_layer",
#                     "west": "room_elven_mage_tower"}},
#     {"id": "room_thiefs_layer", "name": "Thief's Layer", "description": "...",
#      "directions": {"west": "room_outer_courtyard"}, "items": ["elven_herbs"]},
#     {"id": "room_elven_mage_tower", "name": "Elven Mage's Tower", "description": "...",
#      "directions": {"east": "room_outer_courtyard"}, "items": ["healing_potion"]},
#     {"id": "room_dungeon", "name": "Dungeon", "description": "...", "directions": {"east": "room_slaver_market"},
#      "items": ["armor_bone_mingan"]},
#     {"id": "room_military_barracks", "name": "Town Military Barracks", "description": "...",
#      "directions": {"west": "room_slaver_market"}, "items": ["heirloom_sword"]},
# ]
# location_id = {loc["name"]: loc["id"] for loc in locations}
#
#
# # Define NPC interaction functions
# def get_npc_by_location(location_id):
#     return [npc for npc in slaver_town_npc if npc["location_id"] == location_id]
#
#
# def interact_with_npcs_in_room(player, current_room_id):
#     npcs = get_npc_by_location(current_room_id)
#     if npcs:
#         for npc in npcs:
#             print(f"NPC: {npc['name']} - {npc['title']}\nDescription: {npc['description']}\n")
#             action = input(f"Do you want to talk with {npc['name']}? (yes/no): ").strip().lower()
#             if action == 'yes':
#                 conduct_trade(player, npc)
#     else:
#         print("There are no NPCs in this room.")
#
#
# def conduct_trade(player, npc):
#     print(f"\n{npc['name']} says: {'[Some Dialogue]'}\n")
#     while True:
#         print("Trader's inventory:")
#         inventory_empty = True
#         for idx, item_id in enumerate(npc["inventory"]):
#             item_details = next((sword for sword in swords if sword["id"] == item_id), None)
#             item_details = item_details or next((armor for armor in armors if armor["id"] == item_id), None)
#             item_details = item_details or (healing_potion if item_id == healing_potion["id"] else None)
#
#             if item_details:
#                 inventory_empty = False
#                 print(f"{idx + 1}. {item_details['name']} - {item_details['description']}")
#
#         if inventory_empty:
#             print("This trader has nothing to sell.")
#             break
#
#         choice = input("Enter the number of the item you want to buy, or type 'exit' to stop trading: ").strip().lower()
#         if choice == 'exit':
#             print("Exiting trade.")
#             break
#
#         try:
#             choice = int(choice) - 1
#             if 0 <= choice < len(npc["inventory"]):
#                 item_id = npc["inventory"][choice]
#                 buy_item(player, item_id, npc)
#             else:
#                 print("Invalid choice. Please enter a number within the range.")
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#
#
# def buy_item(player, item_id, npc):
#     item_details = next((sword for sword in swords if sword["id"] == item_id), None)
#     item_details = item_details or next((armor for armor in armors if armor["id"] == item_id), None)
#     item_details = item_details or (healing_potion if item_id == healing_potion["id"])
#
#     if item_details:
#         item_value = item_details.get("value", 0)
#         if player["gold"] >= item_value:
#             player["inventory"].append(item_id)
#             player["gold"] -= item_value
#             npc["inventory"].remove(item_id)
#             print(f"You bought {item_details['name']} for {item_value} gold. Your remaining gold: {player['gold']}.")
#         else:
#             print("You don't have enough gold to buy this item.")
#     else:
#         print("Item not found!")
#
#
# # Define player equipment and combat functions
# def equip_armor(player, armor_id):
#     if armor_id in [armor["id"] for armor in armors] and armor_id in player["inventory"]:
#         player["equipped_armors"].append(armor_id)
#         player["inventory"].remove(armor_id)
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         print(f"{armor['name']} has been equipped.")
#     else:
#         print("Armor is not in inventory.")
#
#
# def remove_armor(player, armor_id):
#     if armor_id in player["equipped_armors"]:
#         player["equipped_armors"].remove(armor_id)
#         player["inventory"].append(armor_id)
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         print(f"{armor['name']} has been removed and added to inventory.")
#     else:
#         print("Armor is not equipped.")
#
#
# def calculate_total_health(player):
#     base_health = player["health"]
#     total_health = base_health
#     for armor_id in player["equipped_armors"]:
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         total_health *= armor["multiplier"]
#     return total_health
#
#
# def choose_armor_to_equip(player):
#     while True:
#         print("\nAvailable armors in inventory:")
#         available_armors = [armor for armor in armors if armor["id"] in player["inventory"]]
#         if not available_armors:
#             print("No armor available in inventory.")
#             return
#         for idx, armor in enumerate(available_armors):
#             print(f"{idx + 1}. {armor['name']}")
#         choice = input("Enter the number of the armor you want to equip, or 0 to cancel: ").strip()
#         if choice == '0':
#             print("Exiting inventory.")
#             return
#         try:
#             choice = int(choice) - 1
#             if 0 <= choice < len(available_armors):
#                 armor = available_armors[choice]
#                 equip_armor(player, armor["id"])
#             else:
#                 print("Invalid choice. Please enter a number within the range.")
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#         if input("Do you want to equip another armor? (yes/no): ").strip().lower() != 'yes':
#             break
#
#
# def equip_sword(player, sword_id):
#     if sword_id in [sword["id"] for sword in swords] and sword_id in player["inventory"]:
#         player["equipped_sword"] = sword_id
#         player["inventory"].remove(sword_id)
#         sword = next(sword for sword in swords if sword["id"] == sword_id)
#         print(f"{sword['name']} has been equipped.")
#     else:
#         print("Sword is not in inventory.")
#
#
# def remove_sword(player):
#     if player["equipped_sword"]:
#         player["inventory"].append(player["equipped_sword"])
#         sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
#         print(f"{sword['name']} has been removed and added to inventory.")
#         player["equipped_sword"] = None
#     else:
#         print("No sword is currently equipped.")
#
#
# def calculate_total_damage(player):
#     base_damage = player["damage"]
#     if player["equipped_sword"]:
#         sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
#         multiplier = sword["multiplier"]
#     else:
#         multiplier = 1
#     total_damage = base_damage * multiplier
#     return total_damage
#
#
# def choose_sword_to_equip(player):
#     while True:
#         print("\nAvailable swords in inventory:")
#         available_swords = [sword for sword in swords if sword["id"] in player["inventory"]]
#         if not available_swords:
#             print("No sword available in inventory.")
#             return
#         for idx, sword in enumerate(available_swords):
#             print(f"{idx + 1}. {sword['name']}")
#         choice = input("Enter the number of the sword you want to equip, or 0 to cancel: ").strip()
#         if choice == '0':
#             print("Exiting inventory.")
#             return
#         try:
#             choice = int(choice) - 1
#             if 0 <= choice < len(available_swords):
#                 sword = available_swords[choice]
#                 equip_sword(player, sword["id"])
#             else:
#                 print("Invalid choice. Please enter a number within the range.")
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#         if input("Do you want to equip another sword? (yes/no): ").strip().lower() != 'yes':
#             break
#
#
# def print_inventory_items(inventory):
#     print("Inventory items:")
#     for item in inventory:
#         print(f" - {item}")
#
#
# def use_healing_potion(player):
#     potion_id = healing_potion["id"]
#     if potion_id in player['inventory']:
#         player['health'] += healing_potion["healing"]
#         player['inventory'].remove(potion_id)
#         print(f"You used a healing potion! Health after using healing potion: {player['health']}")
#     else:
#         print("No healing potion left in inventory!")
#
#
# def get_item_description(item_id):
#     for category in [armors, swords]:
#         for item in category:
#             if item["id"] == item_id:
#                 return item["description"]
#     if item_id == healing_potion["id"]:
#         return "A potion that heals 50 health points."
#     return "Item description not found."
#
#
# def manage_inventory(player):
#     while True:
#         print_inventory_items(player["inventory"])
#         print(
#             "Options: 'h' to use healing potion, 'a' to equip armor, 's' to equip sword, 'd' to check item description, any other key to exit inventory.")
#         equip_choice = input("Choose an option: ").lower()
#         if equip_choice == 'h':
#             use_healing_potion(player)
#         elif equip_choice == 'a':
#             choose_armor_to_equip(player)
#         elif equip_choice == 's':
#             choose_sword_to_equip(player)
#         elif equip_choice == 'd':
#             item_id = input("Enter the item ID to view description: ").strip()
#             description = get_item_description(item_id)
#             print(f"Item Description: {description}")
#         else:
#             print("Exiting inventory.")
#             break
#
#
# enemies_data = {
#     "enemy_1": {"name": "Goblin", "health": 30, "damage": 5},
# }
#
#
# def start_combat(player, current_room):
#     if not current_room.get('enemy_ids'):
#         print("There are no enemies in this room.")
#         return False
#
#     enemy_id = current_room['enemy_ids'][0]
#     enemy = enemies_data[enemy_id]
#     print(f"You've encountered a {enemy['name']}.")
#     initial_choice = input("Do you want to engage the enemy? (yes/no): ").lower()
#     while initial_choice not in ['yes', 'no']:
#         initial_choice = input("Invalid input. Do you want to engage the enemy? (yes/no): ").lower()
#
#     if initial_choice == 'no':
#         print("You chose to retreat to the previous room.")
#         return False
#
#     while True:
#         print("\n--- Combat Status ---")
#         print(f"{player['name']}'s Health: {calculate_total_health(player)}")
#         print(f"{enemy['name']}'s Health: {enemy['health']}\n")
#
#         action = input("Do you want to 'attack', 'retreat' or 'i' to open inventory?: ").lower()
#         while action not in ['attack', 'retreat', 'i']:
#             action = input("Invalid input. Do you want to 'attack', 'retreat' or 'i' to open inventory?: ").lower()
#
#         if action == 'retreat':
#             print("You chose to retreat to the previous room.")
#             return False
#
#         if action == 'i':
#             manage_inventory(player)
#             continue
#
#         if action == 'attack':
#             damage_dealt = calculate_total_damage(player)
#             enemy["health"] -= damage_dealt
#             print(f"You dealt {damage_dealt} damage to {enemy['name']}!")
#
#             if enemy["health"] <= 0:
#                 print("You have won against this foe.")
#                 current_room['enemy_ids'].remove(enemy_id)
#                 return True
#
#             player["health"] -= enemy["damage"]
#             print(f"The {enemy['name']} dealt {enemy['damage']} damage to you!")
#
#             if calculate_total_health(player) <= 0:
#                 print("You have lost the battle but not the war.")
#                 print("You can retry now or return to fight later with better sword and armor.")
#                 return False
#
#
# def move_to_previous_room(player, rooms, previous_room_name):
#     if previous_room_name:
#         previous_room = rooms[previous_room_name]
#         print(f"You retreated from the current room and returned to '{previous_room['room_name']}'.")
#         return previous_room_name
#     else:
#         print("There is no previous room to retreat to.")
#         return None
#
#
# def main_game_loop():
#     player = {
#         "name": "Archer",
#         "health": 70,
#         "base_health": 100,
#         "damage": 10,
#         "inventory": ["healing_potion", "katana_sword", "iron_altegin_armor"],
#         "equipped_sword": None,
#         "equipped_armors": [],
#         "gold": 500
#     }
#     current_location_id = "room_slaver_market"
#     current_room = next((room for room in locations if room["id"] == current_location_id), None)
#
#     if not current_room:
#         print(f"Room '{current_location_id}' not found!")
#         return
#
#     print("Welcome to the Game!")
#
#     previous_room_name = None
#
#     while True:
#         print(f"\nYou are now in: {current_room['name']}")
#         print(f"Player's current health: {calculate_total_health(player)}")
#         allowed_actions = ['fight', 'shop', 'items', 'inventory', 'move', 'stats', 'quit']
#         action = input(
#             f"Choose an action: {', '.join(f'\'{action}\'' for action in allowed_actions)}: ").strip().lower()
#
#         if action not in allowed_actions:
#             print("Invalid action. Please choose a valid action.")
#             continue
#
#         if action == "fight":
#             start_combat(player, current_room)
#         elif action == "shop":
#             interact_with_npcs_in_room(player, current_location_id)
#         elif action == "items":
#             # Implement item pick up logic here
#             pass
#         elif action == "inventory":
#             manage_inventory(player)
#         elif action == "move":
#             directions = current_room.get("directions", {})
#         if not directions:
#             print("There are no directions to move from here.")
#             continue
#
#         for direction, room_id in directions.items():
#             room_name = next((loc["name"] for loc in locations if loc["id"] == room_id), None)
#             if room_name:
#                 print(f"{direction.capitalize()} to {room_name}")
#
#         move_direction = input("Choose a direction to move: ").strip().lower()
#         if move_direction in directions:
#             previous_room_name = current_location_id
#             current_location_id = directions[move_direction]
#             current_room = next((room for room in locations if room["id"] == current_location_id), None)
#             if not current_room:
#                 print(f"Room '{current_location_id}' not found!")
#                 return
#         else:
#             print("Invalid direction. Please choose a valid direction.")
#
#         elif action == "stats":
#         print(f"\n--- Player Stats ---")
#         print(f"Name: {player['name']}")
#         print(f"Health: {calculate_total_health(player)}")
#         print(f"Base Damage: {player['damage']}")
#         if player["equipped_sword"]:
#             sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
#             print(f"Equipped Sword: {sword['name']} (Damage Multiplier: {sword['multiplier']})")
#         else:
#             print("Equipped Sword: None")
#
#         equipped_armors = [armor for armor in armors if armor["id"] in player["equipped_armors"]]
#         print("Equipped Armors:")
#         for armor in equipped_armors:
#             print(f" - {armor['name']} (Health Multiplier: {armor['multiplier']})")
#         if not equipped_armors:
#             print(" - None")
#
#         print(f"Gold: {player['gold']}")
#         print("\n--- Inventory ---")
#         print_inventory_items(player["inventory"])
#
#         elif action == "quit":
#         print("Thank you for playing! Goodbye!")
#         break
#
#         if __name__ == "__main__":
#             main_game_loop()
#
# # # Game data and initial setup
# #
# # # NPC Data
# # npc_subutai = {
# #     "id": "npc_subutai",
# #     "name": "Subutai Sibir",
# #     "title": "Blacksmith",
# #     "description": "A nomadic warrior turned blacksmith, Subutai can fill your ears with tales of his exploits in distant lands. This explains why he's one of the best traders in town, possessing swords and armor from different parts of the world.",
# #     "dialogue_id": "dialogue_subutai",
# #     "inventory": ["katana_sword", "iron_altegin_armor", "healing_potion"],
# #     "quest_id": "quest_father_sword",
# #     "location_id": "current_room"
# # }
# #
# # # Dialogues
# # Slaver_Town_Dialogues = {
# #     "dialogue_subutai": {
# #         "greeting": "Welcome, traveler! Looking to buy some high-quality weapons and armor?",
# #     }
# # }
# #
# # # Rooms
# # rooms = {
# #     "previous_room": {"room_name": "Enchanted Forest", "enemy_ids": []},
# #     "current_room": {"room_name": "Dark Cave", "enemy_ids": ["goblin"], "npcs": [npc_subutai],
# #                      "items": ["ancient_scroll", "mysterious_gem"]}
# # }
# #
# # # Weapons and armors
# # swords = [
# #     {"id": "katana_sword", "name": "Katana", "multiplier": 1.5, "description": "A sharp and deadly katana."},
# #     # Define other swords here as needed
# # ]
# #
# # armors = [
# #     {"id": "iron_altegin_armor", "name": "Iron Altegin Armor", "multiplier": 1.2,
# #      "description": "A sturdy iron armor."},
# #     # Define other armors here as needed
# # ]
# #
# # # Enemies data
# # enemies_data = {
# #     "goblin": {"name": "Goblin", "health": 50, "damage": 10},
# #     # Define other enemies as needed
# # }
# #
# # # Healing potion
# # healing_potion = {"id": "healing_potion", "healing": 50, "description": "A potion that heals 50 health points."}
# #
# #
# # # Function Definitions
# #
# # def equip_armor(player, armor_id):
#     if armor_id in [armor["id"] for armor in armors] and armor_id in player["inventory"]:
#         player["equipped_armors"].append(armor_id)
#         player["inventory"].remove(armor_id)
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         print(f"{armor['name']} has been equipped.")
#     else:
#         print("Armor is not in inventory.")
#
#
# def remove_armor(player, armor_id):
#     if armor_id in player["equipped_armors"]:
#         player["equipped_armors"].remove(armor_id)
#         player["inventory"].append(armor_id)
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         print(f"{armor['name']} has been removed and added to inventory.")
#     else:
#         print("Armor is not equipped.")
#
#
# def calculate_total_health(player):
#     base_health = player["health"]
#     total_health = base_health
#     for armor_id in player["equipped_armors"]:
#         armor = next(armor for armor in armors if armor["id"] == armor_id)
#         total_health *= armor["multiplier"]
#     return total_health
#
#
# def choose_armor_to_equip(player):
#     while True:
#         print("\nAvailable armors in inventory:")
#         available_armors = [armor for armor in armors if armor["id"] in player["inventory"]]
#
#         if not available_armors:
#             print("No armor available in inventory.")
#             return
#
#         for idx, armor in enumerate(available_armors):
#             print(f"{idx + 1}. {armor['name']}")
#
#         while True:
#             try:
#                 choice = int(input("Enter the number of the armor you want to equip, or 0 to cancel: "))
#                 if 0 <= choice <= len(available_armors):
#                     break
#                 else:
#                     print("Invalid choice. Please enter a number within the range.")
#             except ValueError:
#                 print("Invalid input. Please enter a numeric value.")
#
#         if choice == 0:
#             print("Exiting inventory.")
#             return
#
#         armor = available_armors[choice - 1]
#
#         while True:
#             action_choice = input(f"Do you want to equip '{armor['name']}'? (yes/no): ").strip().lower()
#             if action_choice in ["yes", "no"]:
#                 break
#             else:
#                 print("Invalid input. Please enter 'yes' or 'no'.")
#
#         if action_choice == 'yes':
#             equip_armor(player, armor["id"])
#         else:
#             print(f"'{armor['name']}' remains in the inventory.")
#
#         continue_choice = input("Do you want to equip another armor? (yes/no): ").strip().lower()
#         if continue_choice != 'yes':
#             print("Exiting inventory.")
#             break
#
#
# def equip_sword(player, sword_id):
#     if sword_id in [sword["id"] for sword in swords] and sword_id in player["inventory"]:
#         player["equipped_sword"] = sword_id
#         player["inventory"].remove(sword_id)
#         sword = next(sword for sword in swords if sword["id"] == sword_id)
#         print(f"{sword['name']} has been equipped.")
#     else:
#         print("Sword is not in inventory.")
#
#
# def remove_sword(player):
#     if player["equipped_sword"]:
#         player["inventory"].append(player["equipped_sword"])
#         sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
#         print(f"{sword['name']} has been removed and added to inventory.")
#         player["equipped_sword"] = None
#     else:
#         print("No sword is currently equipped.")
#
#
# def calculate_total_damage(player):
#     base_damage = player["damage"]
#     if player["equipped_sword"]:
#         sword = next(sword for sword in swords if sword["id"] == player["equipped_sword"])
#         multiplier = sword["multiplier"]
#     else:
#         multiplier = 1
#     total_damage = base_damage * multiplier
#     return total_damage
#
#
# def choose_sword_to_equip(player):
#     while True:
#         print("\nAvailable swords in inventory:")
#         available_swords = [sword for sword in swords if sword["id"] in player["inventory"]]
#
#         if not available_swords:
#             print("No sword available in inventory.")
#             return
#
#         for idx, sword in enumerate(available_swords):
#             print(f"{idx + 1}. {sword['name']}")
#
#         while True:
#             try:
#                 choice = int(input("Enter the number of the sword you want to equip, or 0 to cancel: "))
#                 if 0 <= choice <= len(available_swords):
#                     break
#                 else:
#                     print("Invalid choice. Please enter a number within the range.")
#             except ValueError:
#                 print("Invalid input. Please enter a numeric value.")
#
#         if choice == 0:
#             print("Exiting inventory.")
#             return
#
#         sword = available_swords[choice - 1]
#
#         while True:
#             action_choice = input(f"Do you want to equip '{sword['name']}'? (yes/no): ").strip().lower()
#             if action_choice in ["yes", "no"]:
#                 break
#             else:
#                 print("Invalid input. Please enter 'yes' or 'no'.")
#
#         if action_choice == 'yes':
#             equip_sword(player, sword["id"])
#         else:
#             print(f"'{sword['name']}' remains in the inventory.")
#
#         continue_choice = input("Do you want to equip another sword? (yes/no): ").strip().lower()
#         if continue_choice != 'yes':
#             print("Exiting inventory.")
#             break
#
#
# def print_inventory_items(inventory):
#     print("Inventory items:")
#     for item in inventory:
#         print(f" - {item}")
#
#
# def use_healing_potion(player):
#     potion_id = healing_potion["id"]
#     if potion_id in player['inventory']:
#         player['health'] += healing_potion["healing"]
#         player['inventory'].remove(potion_id)
#         print(f"You used a healing potion! Health after using healing potion: {player['health']}")
#     else:
#         print("No healing potion left in inventory!")
#
#
# def get_item_description(item_id):
#     for category in [armors, swords]:
#         for item in category:
#             if item["id"] == item_id:
#                 return item["description"]
#     if item_id == healing_potion["id"]:
#         return "A potion that heals 50 health points."
#     return "Item description not found."
#
#
# def manage_inventory(player):
#     while True:
#         print_inventory_items(player["inventory"])
#         print(
#             "Options: 'h' to use healing potion, 'a' to equip armor, 's' to equip sword, 'd' to check item description, any other key to exit inventory.")
#         equip_choice = input("Choose an option: ").lower()
#
#         if equip_choice == 'h':
#             use_healing_potion(player)
#         elif equip_choice == 'a':
#             choose_armor_to_equip(player)
#         elif equip_choice == 's':
#             choose_sword_to_equip(player)
#         elif equip_choice == 'd':
#             item_id = input("Enter the item ID to view description: ").strip()
#             description = get_item_description(item_id)
#             print(f"Item Description: {description}")
#         else:
#             print("Exiting inventory.")
#             break
#
#
# def start_combat(player, current_room):
#     if not current_room['enemy_ids']:
#         print("There are no enemies in this room.")
#         return False
#
#     enemy_id = current_room['enemy_ids'][0]
#     enemy = enemies_data[enemy_id]
#     print(f"You have encountered a {enemy['name']}.")
#     initial_choice = input("Do you want to engage the enemy? (yes/no): ").lower()
#
#     while initial_choice not in ['yes', 'no']:
#         initial_choice = input("Invalid input. Do you want to engage the enemy? (yes/no): ").lower()
#
#     if initial_choice == 'no':
#         print("You chose to retreat to the previous room.")
#         return False
#
#     while True:
#         print("\n--- Combat Status ---")
#         print(f"{player['name']}'s Health: {calculate_total_health(player)}")
#         print(f"{enemy['name']}'s Health: {enemy['health']}\n")
#
#         action = input("Do you want to 'attack', 'retreat' or type 'i' to open inventory?: ").lower()
#
#         while action not in ['attack', 'retreat', 'i']:
#             action = input("Invalid input. Do you want to 'attack', 'retreat' or type 'i' to open inventory?: ").lower()
#
#         if action == 'retreat':
#             print("You chose to retreat to the previous room.")
#             return False
#
#         if action == 'i':
#             manage_inventory(player)
#             continue
#
#         if action == 'attack':
#             damage_dealt = calculate_total_damage(player)
#             enemy["health"] -= damage_dealt
#             print(f"You dealt {damage_dealt} damage to {enemy['name']}!")
#
#             if enemy["health"] <= 0:
#                 print("You have won against this foe.")
#                 current_room['enemy_ids'].remove(enemy_id)
#                 return True
#
#             player["health"] -= enemy["damage"]
#             print(f"The {enemy['name']} dealt {enemy['damage']} damage to you!")
#
#             if calculate_total_health(player) <= 0:
#                 print("You have lost the battle but not the war.")
#                 print("You have lost, you can retry now or return to fight later with a better sword and armor.")
#                 return False
#
#
# def move_to_previous_room(player, rooms, previous_room_name):
#     if previous_room_name:
#         previous_room = rooms[previous_room_name]
#         print(f"You retreated from the current room and returned to '{previous_room['room_name']}'.")
#         return previous_room_name
#     else:
#         print("There is no previous room to retreat to.")
#         return None
# def interact_with_npcs_in_room(player, current_room):
#     if 'npcs' in current_room:
#         for npc in current_room['npcs']:
#             print(f"NPC: {npc['name']} - {npc['title']}")
#             action = input(f"Do you want to talk with {npc['name']}? (yes/no): ").strip().lower()
#             if action == 'yes':
#                 conduct_trade(player, npc)
#     else:
#         print("There are no NPCs in this room.")
#
# def get_npc_by_location(location_id):
#     return [npc for npc in slaver_town_npc if npc["location_id"] == location_id]
#
#
# def interact_with_npcs_in_room(player, current_room_id):
#     npcs = get_npc_by_location(current_room_id)
#     if npcs:
#         for npc in npcs:
#             print(f"NPC: {npc['name']} - {npc['title']}\nDescription: {npc['description']}\n")
#             action = input(f"Do you want to talk with {npc['name']}? (yes/no): ").strip().lower()
#             if action == 'yes':
#                 conduct_trade(player, npc)
#     else:
#         print("There are no NPCs in this room.")
#
#
# def conduct_trade(player, npc):
#     dialogue = Slaver_Town_Dialogues.get(npc['dialogue_id'])
#     if dialogue:
#         print(f"\n{npc['name']} says: {dialogue['greeting']}\n")
#     else:
#         print(f"{npc['name']} doesn't have anything to say.\n")
#         return
#
#     while True:
#         print("Trader's inventory:")
#         inventory_empty = True
#         for idx, item in enumerate(npc["inventory"]):
#             item_details = next((sword for sword in swords if sword["id"] == item), None)
#             item_details = item_details or next((armor for armor in armors if armor["id"] == item), None)
#             item_details = item_details or (healing_potion if item == healing_potion["id"] else None)
#             item_details = item_details or (item for item in [heirloom_sword, elven_herbs] if item["id"] == item)
#
#             if item_details:
#                 inventory_empty = False
#                 print(f"{idx + 1}. {item_details['name']} - {item_details['description']}")
#             else:
#                 print(f"{idx + 1}. Unknown Item (ID: {item})")
#
#         if inventory_empty:
#             print("This trader has nothing to sell.")
#             break
#
#         choice = input("Enter the number of the item you want to buy, or type 'exit' to stop trading: ").strip().lower()
#         if choice == 'exit':
#             print("Exiting trade.")
#             break
#
#         try:
#             choice = int(choice) - 1
#             if 0 <= choice < len(npc["inventory"]):
#                 item_id = npc["inventory"][choice]
#                 buy_item(player, item_id, npc)
#             else:
#                 print("Invalid choice. Please enter a number within the range.")
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#
#
# def buy_item(player, item_id, npc):
#     item_details = next((sword for sword in swords if sword["id"] == item_id), None)
#     item_details = item_details or next((armor for armor in armors if armor["id"] == item_id), None)
#     item_details = item_details or (healing_potion if item_id == healing_potion["id"] else None)
#     item_details = item_details or (item for item in [heirloom_sword, elven_herbs] if item["id"] == item_id)
#
#     if item_details:
#         item_value = item_details.get("value", 0)
#         if player["gold"] >= item_value:
#             player["inventory"].append(item_id)
#             player["gold"] -= item_value
#             npc["inventory"].remove(item_id)
#             print(f"You bought {item_details['name']} for {item_value} gold. Your remaining gold: {player['gold']}.")
#         else:
#             print("You don't have enough gold to buy this item.")
#     else:
#         print("Item not found!")
#
#
# def calculate_total_health(player):
#     base_health = player.get("base_health", 100)
#     health = base_health + sum(armor["multiplier"] for armor in armors if armor["id"] in player["inventory"])
#     return health
#
#
# def main_game_loop():
#     player = {
#         "name": "Archer",
#         "health": 70,
#         "base_health": 100,
#         "damage": 10,
#         "inventory": ["healing_potion", "katana_sword", "iron_altegin_armor"],
#         "equipped_sword": None,
#         "equipped_armors": [],
#         "gold": 500
#     }
#
#     current_location_id = "room_slaver_market"
#     current_room = next((room for room in locations if room["id"] == current_location_id), None)
#
#     if not current_room:
#         print(f"Room '{current_location_id}' not found!")
#         return
#
#     print("Welcome to the Game!")
#
#     while True:
#         print(f"\nYou are now in: {current_room['name']}")
#         print(f"Player's current health: {calculate_total_health(player)}")
#
#         allowed_actions = ['fight', 'shop', 'items', 'inventory', 'move', 'stats', 'quit']
#
#         action = input(
#             "Choose an action: " + ", ".join(f"'{action}'" for action in allowed_actions) + ": ").strip().lower()
#
#         if action not in allowed_actions:
#             print("Invalid action. Please choose a valid action.")
#             continue
#
#         if action == "fight":
#             # Implement your combat logic here
#             pass
#         elif action == "shop":
#             interact_with_npcs_in_room(player, current_location_id)
#         elif action == "items":
#             # Implement item pick up logic here
#             pass
#         elif action == "inventory":
#             # Implement inventory management logic here
#             pass
#         elif action == "move":
#             # Implement move logic here
#             pass
#         elif action == "stats":
#             print(f"Player's current health: {calculate_total_health(player)}")
#             print(f"Player's current gold: {player['gold']}")
#         elif action == "quit":
#             print("Thank you for playing! Exiting the game.")
#             break
#
#
# if __name__ == "__main__":
#     main_game_loop()
#
# # def conduct_trade(player, npc):
# #     dialogue = Slaver_Town_Dialogues.get(npc['dialogue_id'])
# #     if dialogue:
# #         print(f"\n{npc['name']} says: {dialogue['greeting']}\n")
# #     else:
# #         print(f"{npc['name']} doesn't have anything to say.\n")
# #         return
# #
# #     while True:
# #         print("Trader's inventory:")
# #         inventory_empty = True
# #         for idx, item in enumerate(npc["inventory"]):
# #             item_details = next((sword for sword in swords if sword["id"] == item), None)
# #             item_details = item_details or next((armor for armor in armors if armor["id"] == item), None)
# #             item_details = item_details or (healing_potion if item == healing_potion["id"] else None)
# #
# #             if item_details:
# #                 inventory_empty = False
# #                 print(f"{idx + 1}. {item_details['name']} - {item_details['description']}")
# #             else:
# #                 print(f"{idx + 1}. Unknown Item (ID: {item})")
# #
# #         if inventory_empty:
# #             print("This trader has nothing to sell.")
# #             break
# #
# #         choice = input("Enter the number of the item you want to buy, or type 'exit' to stop trading: ").strip().lower()
# #         if choice == 'exit':
# #             print("Exiting trade.")
# #             break
# #
# #         try:
# #             choice = int(choice) - 1
# #             if 0 <= choice < len(npc["inventory"]):
# #                 item_id = npc["inventory"][choice]
# #                 buy_item(player, item_id, npc)
# #             else:
# #                 print("Invalid choice. Please enter a number within the range.")
# #         except ValueError:
# #             print("Invalid input. Please enter a numeric value.")
# #
# #
# # def buy_item(player, item_id, npc):
# #     item_details = next((sword for sword in swords if sword["id"] == item_id), None)
# #     item_details = item_details or next((armor for armor in armors if armor["id"] == item_id), None)
# #     item_details = item_details or (healing_potion if item_id == healing_potion["id"] else None)
# #
# #     if item_details:
# #         if player["gold"] >= 50:  # Example price
# #             player["inventory"].append(item_id)
# #             player["gold"] -= 50  # Deduct gold from player
# #             npc["inventory"].remove(item_id)  # Remove item from NPC inventory
# #             print(f"You bought {item_details['name']} for 50 gold. Your remaining gold: {player['gold']}.")
# #         else:
# #             print("You don't have enough gold to buy this item.")
# #     else:
# #         print("Item not found!")
# #
# #
# # # Sample game loop
# # def main_game_loop():
# #     player = {
# #         "name": "Archer",
# #         "health": 70,
# #         "base_health": 100,
# #         "damage": 10,
# #         "inventory": ["healing_potion", "katana_sword", "iron_altegin_armor"],
# #         "equipped_sword": None,
# #         "equipped_armors": [],
# #         "gold": 500
# #     }
# #
# #     previous_room_name = None
# #     current_room_name = "current_room"
# #     current_room = rooms.get(current_room_name, None)
# #
# #     if not current_room:
# #         print(f"Room '{current_room_name}' not found!")
# #         return
# #
# #     print("Welcome to the Game!")
# #
# #     while True:
# #         print(f"\nYou are now in: {current_room['room_name']}")
# #         print(f"Player's current health: {calculate_total_health(player)}")
# #
# #         allowed_actions = ['fight', 'shop', 'items', 'inventory', 'move', 'stats', 'quit']
# #
# #         action = input(
# #             "Choose an action: " + ", ".join(f"'{action}'" for action in allowed_actions) + ": ").strip().lower()
# #
# #         if action not in allowed_actions:
# #             print("Invalid action. Please choose a valid action.")
# #             continue
# #
# #         if action == "fight":
# #             if start_combat(player, current_room):
# #                 print("Combat finished, you can continue exploring or fighting.")
# #             else:
# #                 previous_room_name = move_to_previous_room(player, rooms, previous_room_name)
# #         elif action == "shop":
# #             interact_with_npcs_in_room(player, current_room)
# #         elif action == "items":
# #             pick_up_items_in_room(player, current_room)
# #         elif action == "inventory":
# #             manage_inventory(player)
# #         elif action == "move":
# #             previous_room_name = move_to_previous_room(player, rooms, previous_room_name)
# #         elif action == "stats":
# #             print(f"Player's current health: {calculate_total_health(player)}")
# #             print(f"Player's current gold: {player['gold']}")
# #         elif action == "quit":
# #             print("Thank you for playing! Exiting the game.")
#             break
#
#
# if __name__ == "__main__":
#     main_game_loop()


# Trading functions


# def buy_item(player, item_id, npc):
#     item_details = next((sword for sword in swords if sword["id"] == item_id), None)
#     item_details = item_details or next((armor for armor in armors if armor["id"] == item_id), None)
#     item_details = item_details or (healing_potion if item_id == healing_potion["id"] else None)
#
#     if item_details:
#         if player["gold"] >= 50:  # Example price
#             player["inventory"].append(item_id)
#             player["gold"] -= 50  # Deduct gold from player
#             npc["inventory"].remove(item_id)  # Remove item from NPC inventory
#             print(f"You bought {item_details['name']} for 50 gold. Your remaining gold: {player['gold']}.")
#         else:
#             print("You don't have enough gold to buy this item.")
#     else:
#         print("Item not found!")
# def interact_with_npcs_in_room(player, current_room):
#     if 'npcs' in current_room:
#         for npc in current_room['npcs']:
#             print(f"NPC: {npc['name']} - {npc['title']}")
#             action = input(f"Do you want to talk with {npc['name']}? (yes/no): ").strip().lower()
#             if action == 'yes':
#                 conduct_trade(player, npc)
#     else:
#         print("There are no NPCs in this room.")
#
#
# def conduct_trade(player, npc):
#     dialogue = Slaver_Town_Dialogues.get(npc['dialogue_id'])
#     if dialogue:
#         print(f"\n{npc['name']} says: {dialogue['greeting']}\n")
#     else:
#         print(f"{npc['name']} doesn't have anything to say.\n")
#         return
#
#     while True:
#         print("Trader's inventory:")
#         for idx, item in enumerate(npc["inventory"]):
#             item_details = next((sword for sword in swords if sword["id"] == item), None)
#             item_details = item_details or next((armor for armor in armors if armor["id"] == item), None)
#             item_details = item_details or (healing_potion if item == healing_potion["id"] else None)
#             if item_details:
#                 print(f"{idx + 1}. {item_details['name']} - {item_details['description']}")
#
#         choice = input("Enter the number of the item you want to buy, or type 'exit' to stop trading: ").strip().lower()
#         if choice == 'exit':
#             print("Exiting trade.")
#             break
#
#         try:
#             choice = int(choice) - 1
#             if 0 <= choice < len(npc["inventory"]):
#                 item_id = npc["inventory"][choice]
#                 buy_item(player, item_id, npc)
#             else:
#                 print("Invalid choice. Please enter a number within the range.")
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#
#
# def main_game_loop():
#     player = {
#         "name": "Archer",
#         "health": 100,
#         "base_health": 100,
#         "damage": 10,
#         "inventory": ["healing_potion", "katana_sword", "iron_altegin_armor"],
#         "equipped_sword": None,
#         "equipped_armors": [],
#         "gold": 500
#     }
#
#     previous_room_name = None
#     current_room_name = "current_room"
#     current_room = rooms[current_room_name]
#
#     print("Welcome to the Game!")
#
#     while True:
#         print(f"\nYou are now in: {current_room['room_name']}")
#         print(f"Player's current health: {calculate_total_health(player)}")
#
#         allowed_actions = ['fight', 'shop', 'items', 'inventory', 'move', 'stats', 'quit']
#
#         action = input("Choose an action: " + ", ".join(f"'{action}'" for action in allowed_actions) + ": ").lower()
#
#         if action not in allowed_actions:
#             print("Invalid action. Please choose a valid action.")
#             continue
#
#         if action == "fight":
#             if start_combat(player, current_room):
#                 print("Combat finished, you can continue exploring or fighting.")
#             else:
#                 previous_room_name = move_to_previous_room(player, rooms, previous_room_name)
#         elif action == "shop":
#             interact_with_npcs_in_room(player, current_room)
#         elif action == "items":
#             pick_up_items_in_room(player, current_room)
#         elif action == "inventory":
#             manage_inventory(player)
#         elif action == "move":
#             previous_room_name = move_to_previous_room(player, rooms, previous_room_name)
#         elif action == "stats":
#             print(f"Player's current health: {calculate_total_health(player)}")
#             print(f"Player's current gold: {player['gold']}")
#         elif action == "quit":
#             print("Thank you for playing! Exiting the game.")
#             break
#
#
# if __name__ == "__main__":
#     main_game_loop()
# # Mock data for illustration. Define these according to your game logic.
# rooms = {
#     "current_room": {"room_name": "The Hall of Beginnings", "npcs": [
#         {"name": "Trader Joe", "title": "Merchant", "dialogue_id": 0, "inventory": ["item1", "item2"]}]},
#     # Add other rooms as needed
# }
# Slaver_Town_Dialogues = {0: {"greeting": "Welcome to my shop!"}}
# swords = [{"id": "katana_sword", "name": "Katana", "description": "A sharp blade."}]
# armors = [{"id": "iron_altegin_armor", "name": "Iron Armor", "description": "Protective armor."}]
# healing_potion = {"id": "healing_potion", "name": "Healing Potion", "description": "Restores health."}
#
#
# def calculate_total_health(player):
#     return player["base_health"] + sum(armor.get("health_bonus", 0) for armor in player["equipped_armors"])
#
#
# def start_combat(player, current_room):
#     # Placeholder: Implement actual combat logic
#     print("You have encountered an enemy!")
#     return True  # Return True if the player wins or False if they lose/escape
#
#
# def move_to_previous_room(player, rooms, previous_room_name):
#     # Placeholder: Implement actual movement logic to previous room
#     if previous_room_name:
#         current_room = rooms.get(previous_room_name, None)
#         if current_room:
#             print(f"You move back to {previous_room_name}")
#             return previous_room_name  # Update the current room
#     print("No previous room to move to.")
#     return previous_room_name  # Stay in the current room
#
#
# def pick_up_items_in_room(player, current_room):
#     # Placeholder: Implement actual item pickup logic
#     print("Items picked up.")
#
#
# def manage_inventory(player):
#     # Placeholder: Implement actual inventory management logic
#     print("Managing inventory...")
#
#
# def main_game_loop():
#     player = {
#         "name": "Archer",
#         "health": 100,
#         "base_health": 100,
#         "damage": 10,
#         "inventory": ["healing_potion", "katana_sword", "iron_altegin_armor"],
#         "equipped_sword": None,
#         "equipped_armors": [],
#         "gold": 500
#     }
#
#     previous_room_name = None
#     current_room_name = "current_room"
#     current_room = rooms.get(current_room_name, None)
#
#     if not current_room:
#         print(f"Room '{current_room_name}' not found!")
#         return
#
#     print("Welcome to the Game!")
#
#     while True:
#         print(f"\nYou are now in: {current_room['room_name']}")
#         print(f"Player's current health: {calculate_total_health(player)}")
#
#         allowed_actions = ['fight', 'shop', 'items', 'inventory', 'move', 'stats', 'quit']
#
#         action = input(
#             "Choose an action: " + ", ".join(f"'{action}'" for action in allowed_actions) + ": ").strip().lower()
#
#         if action not in allowed_actions:
#             print("Invalid action. Please choose a valid action.")
#             continue
#
#         if action == "fight":
#             if start_combat(player, current_room):
#                 print("Combat finished, you can continue exploring or fighting.")
#             else:
#                 previous_room_name = move_to_previous_room(player, rooms, previous_room_name)
#         elif action == "shop":
#             interact_with_npcs_in_room(player, current_room)
#         elif action == "items":
#             pick_up_items_in_room(player, current_room)
#         elif action == "inventory":
#             manage_inventory(player)
#         elif action == "move":
#             previous_room_name = move_to_previous_room(player, rooms, previous_room_name)
#         elif action == "stats":
#             print(f"Player's current health: {calculate_total_health(player)}")
#             print(f"Player's current gold: {player['gold']}")
#         elif action == "quit":
#             print("Thank you for playing! Exiting the game.")
#             break
#
#
# if __name__ == "__main__":
#     main_game_loop()

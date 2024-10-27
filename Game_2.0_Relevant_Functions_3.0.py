# Define dictionaries with items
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

# Combine items into a single dictionary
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
        # Add NPCs for a previous room if needed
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


def choose_item_to_buy(player, npc):
    """
    This function allows the player to choose an item to buy from the NPC's inventory.

    Args:
    player (dict): The dictionary containing player's attributes.
    npc (dict): The dictionary containing NPC's details.

    Returns:
    bool: False if player chooses to cancel and return to interaction prompt, True otherwise.
    """
    while True:
        interact_with_npc(player, npc)
        choice = input("Enter the item ID you want to buy, or '0' to cancel and return to NPC interaction: ").strip()

        if choice == '0':
            print("Returning to NPC interaction.")
            return False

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
            print("Returning to NPC interaction.")
            return False

    print(f"Player's inventory after purchase: {player['inventory']}")
    print(f"NPC's inventory after purchase: {npc['inventory']}")
    print(f"Player's remaining gold: {player['gold']}")
    return True


def interact_with_npc_prompt(player, npc):
    """
    This function prompts the player to choose whether or not to interact with the NPC.

    Args:
    player (dict): The dictionary containing player's attributes.
    npc (dict): The dictionary containing NPC's details.
    """
    while True:
        interact_choice = input(f"Do you want to interact with {npc['name']}? (y): ").strip().lower()
        if interact_choice == 'y':
            while True:
                if not choose_item_to_buy(player, npc):
                    break  # Exit item selection and return to interaction prompt

        else:
            print("Invalid input. Please enter 'y'.")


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

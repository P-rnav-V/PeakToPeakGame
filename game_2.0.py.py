#!/usr/bin/python3

#from map import rooms
#from player import *
#from items import *
#from gameparser import *
#WEIGHT_LIMIT = 2.0



def list_of_items(items):
    """This function takes a list of items (see items.py for the definition) and
    returns a comma-separated list of item names (as a string). For example:

    >>> list_of_items([item_pen, item_handbook])
    'a pen, a student handbook'

    >>> list_of_items([item_id])
    'id card'

    >>> list_of_items([])
    ''

    >>> list_of_items([item_money, item_handbook, item_laptop])
    'money, a student handbook, laptop'

    """
    return', '.join(item['name'] for item in items)
    pass


def print_room_items(room):
    """This function takes a room as an input and nicely displays a list of items
    found in this room (followed by a blank line). If there are no items in
    the room, nothing is printed. See map.py for the definition of a room, and
    items.py for the definition of an item. This function uses list_of_items()
    to produce a comma-separated list of item names. For example:

    >>> print_room_items(rooms["Reception"])
    There is a pack of biscuits, a student handbook here.
    <BLANKLINE>

    >>> print_room_items(rooms["Office"])
    There is a pen here.
    <BLANKLINE>

    >>> print_room_items(rooms["Admins"])

    (no output)

    Note: <BLANKLINE> here means that doctest should expect a blank line.

    """
    if room.get("items"):
         print(f"There is {list_of_items(room['items'])} here.")
         print()
    else:
         return      #print()



def print_inventory_items(items):
    """This function takes a list of inventory items and displays it nicely, in a
    manner similar to print_room_items(). The only difference is in formatting:
    print "You have ..." instead of "There is ... here.". For example:

    >>> print_inventory_items(inventory)
    You have id card, laptop, money.
    <BLANKLINE>

    """
    if 0 == len(items):
        return           #if items:
    print(f"You have {list_of_items(items)}.")
    print()
    #else:
         #return         #print("You have no items.")
# player.py

def equip_armor(player, armor_name):
    """
    This function equips an armor to the player.

    Args:
    player (dict): The dictionary containing player's attributes.
    armor_name (str): The name of the armor to be equipped.
    """
    if armor_name in armors and armor_name in player["inventory"]:
        player["equipped_armors"].append(armor_name)
        player["inventory"].remove(armor_name)
        print(f"{armors[armor_name]['name']} has been equipped.")
    else:
        print("Armor is not in inventory.")
def remove_armor(player, armor_name):
    """
    This function removes an equipped armor from the player.

    Args:
    player (dict): The dictionary containing player's attributes.
    armor_name (str): The name of the armor to be removed.
    """
    if armor_name in player["equipped_armors"]:
        player["equipped_armors"].remove(armor_name)
        player["inventory"].append(armor_name)
        print(f"{armors[armor_name]['name']} has been removed and added to inventory.")
    else:
        print("Armor is not equipped.")

def calculate_total_health(player):
            """
            This function calculates the total health of the player,
            considering all equipped armors and their multipliers.

            Args:
            player (dict): The dictionary containing player's attributes, including health and equipped_armors.

            Returns:
            int: The total health of the player considering armor multipliers.
            """
            base_health = player["health"]
            total_health = base_health
            for armor_name in player["equipped_armors"]:
                total_health *= armors[armor_name]["multiplier"]
            return total_health
def choose_armor_to_equip(player):
    """
    This function allows the player to choose whether to equip an armor from their inventory or not.

    Args:
    player (dict): The dictionary containing player's attributes.
    """
    print("Available armors in inventory:")
    available_armor_names = [armors[item]["name"] for item in player["inventory"] if item in armors]

    if not available_armor_names:
        print("No armor available in inventory.")
        return

    for idx, armor_name in enumerate(available_armor_names):
        print(f"{idx + 1}. {armor_name} ({player['inventory'][player['inventory'].index(list(armors.keys())[idx])]})")

    choice = int(input("Enter the number of the armor you want to interact with, or 0 to cancel: "))

    if 0 < choice <= len(available_armor_names):
        armor_key = list(armors.keys())[choice - 1]
        action_choice = input(f"Do you want to equip '{armors[armor_key]['name']}'? (yes/no): ").strip().lower()

        if action_choice == 'yes':
            equip_armor(player, armor_key)
        else:
            print(f"'{armors[armor_key]['name']}' remains in the inventory.")
    elif choice == 0:
        print("No armor was equipped.")
    else:
        print("Invalid choice.")

def equip_sword(player, sword_name):
        """
        This function equips a sword to the player.

        Args:
        player (dict): The dictionary containing player's attributes.
        sword_name (str): The name of the sword to be equipped.
        """
        if sword_name in swords and sword_name in player["inventory"]:
            player["equipped_sword"] = sword_name
            player["inventory"].remove(sword_name)
            print(f"{swords[sword_name]['name']} has been equipped.")
        else:
            print("Sword is not in inventory.")

def remove_sword(player):
        """
        This function removes the currently equipped sword from the player.

        Args:
        player (dict): The dictionary containing player's attributes.
        """
        if player["equipped_sword"]:
            player["inventory"].append(player["equipped_sword"])
            print(f"{swords[player['equipped_sword']]['name']} has been removed and added to inventory.")
            player["equipped_sword"] = None
        else:
            print("No sword is currently equipped.")
def calculate_total_damage(player):
    """
    This function calculates the total damage of the player,
    considering the equipped sword's multiplier.

    Args:
    player (dict): The dictionary containing player's attributes, including base_damage and equipped_sword.

    Returns:
    float: The total damage of the player considering the sword multiplier.
    """
    base_damage = player["base_damage"]
    if player["equipped_sword"]:
        multiplier = swords[player["equipped_sword"]]["multiplier"]
    else:
        multiplier = 1
    total_damage = base_damage * multiplier
    return total_damage
def choose_sword_to_equip(player):
    """
    This function allows the player to choose whether to equip a sword from their inventory or not.

    Args:
    player (dict): The dictionary containing player's attributes.
    """
    print("Available swords in inventory:")
    available_sword_names = [swords[item]["name"] for item in player["inventory"] if item in swords]

    if not available_sword_names:
        print("No sword available in inventory.")
        return

    for idx, sword_name in enumerate(available_sword_names):
        print(f"{idx + 1}. {sword_name} ({player['inventory'][idx]})")

    choice = int(input("Enter the number of the sword you want to interact with, or 0 to cancel: "))

    if 0 < choice <= len(available_sword_names):
        sword_key = player["inventory"][choice - 1]
        action_choice = input(f"Do you want to equip '{swords[sword_key]['name']}'? (yes/no): ").strip().lower()

        if action_choice == 'yes':
            equip_sword(player, sword_key)
        else:
            print(f"'{swords[sword_key]['name']}' remains in the inventory.")
    elif choice == 0:
        print("No sword was equipped.")
    else:
        print("Invalid choice.")


def print_room(room):
    """This function takes a room as an input and nicely displays its name
    and description. The room argument is a dictionary with entries "name",
    "description" etc. (see map.py for the definition). The name of the room
    is printed in all capitals and framed by blank lines. Then follows the
    description of the room and a blank line again. If there are any items
    in the room, the list of items is printed next followed by a blank line
    (use print_room_items() for this). For example:

    >>> print_room(rooms["Office"])
    <BLANKLINE>
    THE GENERAL OFFICE
    <BLANKLINE>
    You are standing next to the cashier's till at
    30-36 Newport Road. The cashier looks at you with hope
    in their eyes. If you go west you can return to the
    Queen's Buildings.
    <BLANKLINE>
    There is a pen here.
    <BLANKLINE>

    >>> print_room(rooms["Reception"])
    <BLANKLINE>
    RECEPTION
    <BLANKLINE>
    You are in a maze of twisty little passages, all alike.
    Next to you is the School of Computer Science and
    Informatics reception. The receptionist, Matt Strangis,
    seems to be playing an old school text-based adventure
    game on his computer. There are corridors leading to the
    south and east. The exit is to the west.
    <BLANKLINE>
    There is a pack of biscuits, a student handbook here.
    <BLANKLINE>

    >>> print_room(rooms["Admins"])
    <BLANKLINE>
    MJ AND SIMON'S ROOM
    <BLANKLINE>
    You are leaning agains the door of the systems managers'
    room. Inside you notice Matt "MJ" John and Simon Jones. They
    ignore you. To the north is the reception.
    <BLANKLINE>

    Note: <BLANKLINE> here means that doctest should expect a blank line.
    """
    # Display room name
    print()
    print(room["name"].upper())
    print()
    # Display room description
    print(room["description"])
    print()
    print_room_items(room)

def exit_leads_to(exits, direction):
    """This function takes a dictionary of exits and a direction (a particular
    exit taken from this dictionary). It returns the name of the room into which
    this exit leads. For example:

    >>> exit_leads_to(rooms["Reception"]["exits"], "south")
    "MJ and Simon's room"
    >>> exit_leads_to(rooms["Reception"]["exits"], "east")
    "your personal tutor's office"
    >>> exit_leads_to(rooms["Tutor"]["exits"], "west")
    'Reception'
    """
    return rooms[exits[direction]]["name"]


def print_exit(direction, leads_to):
    """This function prints a line of a menu of exits. It takes a direction (the
    name of an exit) and the name of the room into which it leads (leads_to),
    and should print a menu line in the following format:

    GO <EXIT NAME UPPERCASE> to <where it leads>.

    For example:
    >>> print_exit("east", "you personal tutor's office")
    GO EAST to you personal tutor's office.
    >>> print_exit("south", "MJ and Simon's room")
    GO SOUTH to MJ and Simon's room.
    """
    print(f"GO {direction.upper()} to {leads_to}.")


def print_menu(exits, room_items, inv_items):
    """This function displays the menu of available actions to the player. The
    argument exits is a dictionary of exits as exemplified in map.py. The
    arguments room_items and inv_items are the items lying around in the room
    and carried by the player respectively. The menu should, for each exit,
    call the function print_exit() to print the information about each exit in
    the appropriate format. The room into which an exit leads is obtained
    using the function exit_leads_to(). Then, it should print a list of commands
    related to items: for each item in the room print

    "TAKE <ITEM ID> to take <item name>."

    and for each item in the inventory print

    "DROP <ITEM ID> to drop <item name>."

    For example, the menu of actions available at the Reception may look like this:

    You can:
    GO EAST to your personal tutor's office.
    GO WEST to the parking lot.
    GO SOUTH to MJ and Simon's room.
    TAKE BISCUITS to take a pack of biscuits.
    TAKE HANDBOOK to take a student handbook.
    DROP ID to drop your id card.
    DROP LAPTOP to drop your laptop.
    DROP MONEY to drop your money.
    What do you want to do?

    """
    print("You can:")
    # Iterate over available exits
    for direction in exits:
        leads_to = exit_leads_to(exits, direction)
         #Print the exit name and where it leads to
         print_exit(direction, leads_to)
        for item in room_items:
            print(f"TAKE {item['id'].upper()} to take {item['name'].lower()}.")
        for item in inv_items:
            print(f"DROP {item['id'].upper()} to drop {item['name']}.")
    print("What do you want to do?")
    #
    # COMPLETE ME!
    #
def print_menu(exits, room_items, inv_items, player):
        """This function displays the menu of available actions to the player. The
        argument exits is a dictionary of exits as exemplified in map.py. The
        arguments room_items and inv_items are the items lying around in the room
        and carried by the player respectively. The player argument is the
        player's attributes including inventory, equipped items, etc. The menu
        should, for each exit, call the function print_exit() to print the
        information about each exit in the appropriate format. The room into which
        an exit leads is obtained using the function exit_leads_to(). Then, it
        should print a list of commands related to items: for each item in the
        room print

        "TAKE <ITEM ID> to take <item name>."

        and for each item in the inventory print

        "DROP <ITEM ID> to drop <item name>."

        The menu should also print commands for equipping and removing armors and
        swords from the inventory. For example:

        You can:
        GO EAST to your personal tutor's office.
        GO WEST to the parking lot.
        GO SOUTH to MJ and Simon's room.
        TAKE BISCUITS to take a pack of biscuits.
        TAKE HANDBOOK to take a student handbook.
        DROP ID to drop your id card.
        DROP LAPTOP to drop your laptop.
        DROP MONEY to drop your money.
        EQUIP ARMOR KNIGHT_ARMOR to equip knight armor.
        REMOVE ARMOR KNIGHT_ARMOR to remove knight armor.
        EQUIP SWORD KATANA to equip katana.
        REMOVE SWORD to remove your current sword.
        What do you want to do?
        """

        print("You can:")
        # Iterate over available exits
        for direction in exits:
            leads_to = exit_leads_to(exits, direction)
            # Print the exit name and where it leads to
            print_exit(direction, leads_to)

        # Print taking items options
        for item in room_items:
            print(f"TAKE {item['id'].upper()} to take {item['name'].lower()}.")

        # Print dropping items options
        for item in inv_items:
            print(f"DROP {item['id'].upper()} to drop {item['name'].lower()}.")

        # Print equipping armor options
        for armor in player['inventory']:
            if armor in armors:
                print(f"EQUIP ARMOR {armor.upper()} to equip {armors[armor]['name']}.")

        # Print removing equipped armor options
        for armor in player['equipped_armors']:
            if armor in armors:
                print(f"REMOVE ARMOR {armor.upper()} to remove {armors[armor]['name']}.")

        # Print equipping sword options
        for sword in player['inventory']:
            if sword in swords:
                print(f"EQUIP SWORD {sword.upper()} to equip {swords[sword]['name']}.")

        # Print removing the equipped sword option
        if player['equipped_sword']:
            print("REMOVE SWORD to remove your current sword.")

        print("What do you want to do?")



def is_valid_exit(exits, chosen_exit):
    """This function checks, given a dictionary "exits" (see map.py) and
    a players's choice "chosen_exit" whether the player has chosen a valid exit.
    It returns True if the exit is valid, and False otherwise. Assume that
    the name of the exit has been normalised by the function normalise_input().
    For example:

    >>> is_valid_exit(rooms["Reception"]["exits"], "south")
    True
    >>> is_valid_exit(rooms["Reception"]["exits"], "up")
    False
    >>> is_valid_exit(rooms["Parking"]["exits"], "west")
    False
    >>> is_valid_exit(rooms["Parking"]["exits"], "east")
    True
    """
    return chosen_exit in exits


def execute_go(direction):
    """This function, given the direction (e.g. "south") updates the current room
    to reflect the movement of the player if the direction is a valid exit
    (and prints the name of the room into which the player is
    moving). Otherwise, it prints "You cannot go there."
    """
    global current_room
    if is_valid_exit(current_room["exits"], direction):
        current_room = move(current_room["exits"], direction)
        print(f"You are now in {current_room['name']}.")
    else:
        print("You cannot go there.")

def calculate_inventory_mass(inventory):
    """Calculate the total mass of the items in the inventory."""
    return sum(item['mass'] for item in inventory)


def execute_take(item_id):
    """This function takes an item_id as an argument and moves this item from the
    list of items in the current room to the player's inventory. However, if
    there is no such item in the room, this function prints
    "You cannot take that."
    """
    global current_room, inventory
    if "items" not in current_room:
        print("There are no items in this room.")
        return
    item = next((item for item in current_room["items"] if item["id"] == item_id), None)
    if item:
        if calculate_inventory_mass(inventory) + item["mass"] > WEIGHT_LIMIT:
            print("You cannot take that. It would exceed your weight limit.")
        else:
            current_room["items"].remove(item)
            inventory.append(item)
            print(f"Taken {item['name']}.")
    else:
        print("You cannot take that.")


def execute_drop(item_id):
    """This function takes an item_id as an argument and moves this item from the
    player's inventory to list of items in the current room. However, if there is
    no such item in the inventory, this function prints "You cannot drop that."
    """
    global current_room, inventory
    item = next((item for item in inventory if item['id'] == item_id), None)
    if item:
        inventory.remove(item)
        current_room["items"].append(item)
        print(f"Dropped {item['name']}.")
    else:
        print("You cannot drop that.")


def execute_command(command):
    """This function takes a command (a list of words as returned by
    normalise_input) and, depending on the type of action (the first word of
    the command: "go", "take", or "drop"), executes either execute_go,
    execute_take, or execute_drop, supplying the second word as the argument.

    """

    if 0 == len(command):
        return

    if command[0] == "go":
        if len(command) > 1:
            execute_go(command[1])
        else:
            print("Go where?")

    elif command[0] == "take":
        if len(command) > 1:
            execute_take(command[1])
        else:
            print("Take what?")

    elif command[0] == "drop":
        if len(command) > 1:
            execute_drop(command[1])
        else:
            print("Drop what?")

    else:
        print("This makes no sense.")


def menu(exits, room_items, inv_items):
    """This function, given a dictionary of possible exits from a room, and a list
    of items found in the room and carried by the player, prints the menu of
    actions using print_menu() function. It then prompts the player to type an
    action. The players's input is normalised using the normalise_input()
    function before being returned.

    """
    # Display menu
    print_menu(exits, room_items, inv_items)

    # Read player's input
    user_input = input("> ")

    # Normalise the input
    normalised_user_input = normalise_input(user_input)

    return normalised_user_input


def move(exits, direction):
    """This function returns the room into which the player will move if, from a
    dictionary "exits" of avaiable exits, they choose to move towards the exit
    with the name given by "direction". For example:

    >> move(rooms["Reception"]["exits"], "south") == rooms["Admins"]
    True
    >>> move(rooms["Reception"]["exits"], "east") == rooms["Tutor"]
    True
    >>> move(rooms["Reception"]["exits"], "west") == rooms["Office"]
    False
    """

    # Next room to go to
    return rooms[exits[direction]]
# Utility functions for managing items

def list_of_items(items):
    """
    This function takes a list of items and returns a comma-separated list of item names (as a string).
    """
    return ', '.join(item['name'] for item in items)


def print_room_items(room):
    """
    This function takes a room as input and displays a list of items found in this room.
    """
    if room.get("items"):
        print(f"There is {list_of_items(room['items'])} here.")
        print()
    else:
        return


def print_inventory_items(items):
    """
    This function takes a list of inventory items and displays it nicely.
    """
    if len(items) == 0:
        return
    print(f"You have {list_of_items(items)}.")
    print()


# Functions to manage armor and swords

def equip_armor(player, armor_name):
    """
    This function equips an armor to the player.
    """
    if armor_id in armors and armor_id in player["inventory"]:
        player["equipped_armors"].append(armor_name)
        player["inventory"].remove(armor_name)
        print(f"{armors[armor_name]['name']} has been equipped.")
    else:
        print("Armor is not in inventory.")


def remove_armor(player, armor_name):
    """
    This function removes an equipped armor from the player.
    """
    if armor_name in player["equipped_armors"]:
        player["equipped_armors"].remove(armor_name)
        player["inventory"].append(armor_name)
        print(f"{armors[armor_name]['name']} has been removed and added to inventory.")
    else:
        print("Armor is not equipped.")


def calculate_total_health(player):
    """
    This function calculates the total health of the player,
    considering all equipped armors and their multipliers.
    """
    base_health = player["health"]
    total_health = base_health
    for armor_name in player["equipped_armors"]:
        total_health *= armors[armor_name]["multiplier"]
    return total_health


# def choose_armor_to_equip(player):
#     """
#     This function allows the player to choose whether to equip an armor from their inventory or not.
#     """
#     print("Available armors in inventory:")
#     available_armor_names = [armors["id"] for item in player["inventory"] if item in armors]
#
#     if not available_armor_names:
#         print("No armor available in inventory.")
#         return
#
#     for idx, armor_name in enumerate(available_armor_names):
#         print(f"{idx + 1}. {armor["name"]} ({player['inventory'][player['inventory'].index(list(armors.keys())[idx])]})")
#
#     choice = int(input("Enter the number of the armor you want to interact with, or 0 to cancel: "))
#
#     if 0 < choice <= len(available_armor_names):
#         armor_key = list(armors.keys())[choice - 1]
#         action_choice = input(f"Do you want to equip '{armors[armor_key]['name']}'? (yes/no): ").strip().lower()
#
#         if action_choice == 'yes':
#             equip_armor(player, armor_key)
#         else:
#             print(f"'{armors[armor_key]['name']}' remains in the inventory.")
#     elif choice == 0:
#         print("No armor was equipped.")
#     else:
#         print("Invalid choice.")


# def equip_sword(player, sword_name):
#     """
#     This function equips a sword to the player.
#     """
#     if sword_name in swords and sword_name in player["inventory"]:
#         player["equipped_sword"] = sword_name
#         player["inventory"].remove(sword_name)
#         print(f"{swords[sword_name]['name']} has been equipped.")
#     else:
#         print("Sword is not in inventory.")
# armors = [
#     {
#         "id": "bone_mingan_armor",
#         "name": "Bone Mingan Armour",
#         "type": "armor",
#         "description": "A strong armor made from the bones of mythical creatures. Increases health by 2x.",
#         "multiplier": 2,
#         "value": 50
#     },
#     {
#         "id": "iron_altegin_armor",
#         "name": "Iron Altegin Armour",
#         "type": "armor",
#         "description": "A heavy iron armor forged by the Altegin blacksmiths. Increases health by 4x.",
#         "multiplier": 4,
#         "value": 100
#     },
#     {
#         "id": "tengris_spirit",
#         "name": "Tengris Spirit",
#         "type": "armor",
#         "description": "A mystical armor imbued with the spirit of Tengris. Increases health by 6x.",
#         "multiplier": 6,
#         "value": 200
#     }
# ]
#

# def choose_armor_to_equip(player):
#     """
#     This function allows the player to choose whether to equip an armor from their inventory or not.
#     """
#     print("Available armors in inventory:")
#
#     # Extracting the names and availability of armors in the player's inventory
#     available_armors = [
#         (idx, armor) for idx, armor in enumerate(armors)
#         if armor["id"] in player["inventory"]
#     ]
#     available_armor_names = [armor["name"] for _, armor in available_armors]
#
#     if not available_armor_names:
#         print("No armor available in inventory.")
#         return
#
#     for idx, armor_name in enumerate(available_armor_names):
#         print(f"{idx + 1}. {armor_name} ({player['inventory'][available_armors[idx][1]['id']]})")
#
#     choice = int(input("Enter the number of the armor you want to interact with, or 0 to cancel: "))
#
#     if 0 < choice <= len(available_armor_names):
#         armor_idx = available_armors[choice - 1][0]
#         armor_item = armors[armor_idx]
#         action_choice = input(f"Do you want to equip '{armor_item['name']}'? (yes/no): ").strip().lower()
#
#         if action_choice == 'yes':
#             equip_armor(player, armor_item["id"])
#         else:
#             print(f"'{armor_item['name']}' remains in the inventory.")
#     elif choice == 0:
#         print("No armor was equipped.")
#     else:
#         print("Invalid choice.")
#
#
# def equip_armor(player, armor_id):
#     player["equipped_armor"] = armor_id
#     armor_item = next((item for item in armors if item["id"] == armor_id), None)
#     print(f"You have equipped the {armor_item['name']}.")
# armors = [
#     {
#         "id": "bone_mingan_armor",
#         "name": "Bone Mingan Armour",
#         "type": "armor",
#         "description": "A strong armor made from the bones of mythical creatures. Increases health by 2x.",
#         "multiplier": 2,
#         "value": 50
#     },
#     {
#         "id": "iron_altegin_armor",
#         "name": "Iron Altegin Armour",
#         "type": "armor",
#         "description": "A heavy iron armor forged by the Altegin blacksmiths. Increases health by 4x.",
#         "multiplier": 4,
#         "value": 100
#     },
#     {
#         "id": "tengris_spirit",
#         "name": "Tengris Spirit",
#         "type": "armor",
#         "description": "A mystical armor imbued with the spirit of Tengris. Increases health by 6x.",
#         "multiplier": 6,
#         "value": 200
#     }
# ]
#

def choose_armor_to_equip(player):
    """
    This function allows the player to choose whether to equip an armor from their inventory or not.
    """
    print("Available armors in inventory:")

    # Extracting the names and availability of armors in the player's inventory
    available_armors = [
        (idx, armor) for idx, armor in enumerate(armors)
        if armor["id"] in player["inventory"]
    ]
    available_armor_names = [armor["name"] for _, armor in available_armors]

    if not available_armor_names:
        print("No armor available in inventory.")
        return

    for idx, armor_name in enumerate(available_armor_names):
        print(f"{idx + 1}. {armor_name} ({player['inventory'][available_armors[idx][1]['id']]})")

    choice = int(input("Enter the number of the armor you want to interact with, or 0 to cancel: "))

    if 0 < choice <= len(available_armor_names):
        armor_idx = available_armors[choice - 1][0]
        armor_item = armors[armor_idx]
        action_choice = input(f"Do you want to equip '{armor_item['name']}'? (yes/no): ").strip().lower()

        if action_choice == 'yes':
            equip_armor(player, armor_item["id"])
        else:
            print(f"'{armor_item['name']}' remains in the inventory.")
    elif choice == 0:
        print("No armor was equipped.")
    else:
        print("Invalid choice.")


def equip_armor(player, armor_id):
    player["equipped_armor"] = armor_id
    armor_item = next((item for item in armors if item["id"] == armor_id), None)
    print(f"You have equipped the {armor_item['name']}.")


# Example usage of player inventory
# player = {
#     "name": "Player1",
#     "health": 80,
#     "inventory": {
#         "bone_mingan_armor": 1,
#         "healing_potion": 3,
#         "gold": 100
#     },
#     "equipped_armor": None
# }
#
# # Test the function
# choose_armor_to_equip(player)



# Example usage of player inventory
# player = {
#     "name": "Player1",
#     "health": 80,
#     "inventory": {
#         "bone_mingan_armor": 1,
#         "healing_potion": 3,
#         "gold": 100
#     },
#     "equipped_armor": None
# }
#
# # Test the function
# choose_armor_to_equip(player)


def remove_sword(player):
    """
    This function removes the currently equipped sword from the player.
    """
    if player["equipped_sword"]:
        player["inventory"].append(player["equipped_sword"])
        print(f"{swords[player['equipped_sword']]['name']} has been removed and added to inventory.")
        player["equipped_sword"] = None
    else:
        print("No sword is currently equipped.")


def calculate_total_damage(player):
    """
    This function calculates the total damage of the player,
    considering the equipped sword's multiplier.
    """
    base_damage = player["base_damage"]
    if player["equipped_sword"]:
        multiplier = swords[player["equipped_sword"]]["multiplier"]
    else:
        multiplier = 1
    total_damage = base_damage * multiplier
    return total_damage

def choose_sword_to_equip(player):
    """
    This function allows the player to choose whether to equip a sword from their inventory or not.
    """
    print("Available swords in inventory:")

    # Extracting the names and availability of swords in the player's inventory
    available_swords = [
        (idx, sword) for idx, sword in enumerate(swords)
        if sword["id"] in player["inventory"]
    ]
    available_sword_names = [sword["name"] for _, sword in available_swords]

    if not available_sword_names:
        print("No sword available in inventory.")
        return

    for idx, sword_name in enumerate(available_sword_names):
        print(f"{idx + 1}. {sword_name} ({player['inventory'][available_swords[idx][1]['id']]})")

    choice = int(input("Enter the number of the sword you want to interact with, or 0 to cancel: "))

    if 0 < choice <= len(available_sword_names):
        sword_idx = available_swords[choice - 1][0]
        sword_item = swords[sword_idx]
        action_choice = input(f"Do you want to equip '{sword_item['name']}'? (yes/no): ").strip().lower()

        if action_choice == 'yes':
            equip_sword(player, sword_item["id"])
        else:
            print(f"'{sword_item['name']}' remains in the inventory.")
    elif choice == 0:
        print("No sword was equipped.")
    else:
        print("Invalid choice.")


def equip_sword(player, sword_id):
    player["equipped_sword"] = sword_id
    sword_item = next((item for item in swords if item["id"] == sword_id), None)
    print(f"You have equipped the {sword_item['name']}.")


def use_healing_potion(player):
    if "healing_potion" in player['inventory'] and player['inventory']['healing_potion'] > 0:
        player['health'] += healing_potion["healing"]
        player['inventory']['healing_potion'] -= 1

        # Remove potion from inventory if the quantity is zero
        if player['inventory']['healing_potion'] == 0:
            del player['inventory']['healing_potion']

        print(f"Health after using healing potion: {player['health']}")
    else:
        print("No healing potion left in inventory!")


# Functions to handle room logic

def create_room(room_name, enemy=None):
    """
    Create a room instance.
    """
    return {"room_name": room_name, "enemy": enemy, "entered": False, "items": []}


def enter_room(player, room, previous_room=None):
    """
    Function to enter a room and handle the encounter.
    """
    print(f"To open your inventory, type 'i'.")
    print(f"Entering '{room['room_name']}'...\n")

    while True:
        if not room["enemy"]:
            room["entered"] = True
            print(f"Room '{room['room_name']}' is safe. You have entered successfully.")
            print_room_items(room)
            prompt_for_inventory(player)
            return True
        else:
            print(f"Room '{room['room_name']}' is guarded by {room['enemy']['name']}.")
            combat_result = start_combat(player, room["enemy"])
            if combat_result:
                room["entered"] = True
                print(f"You have successfully entered '{room['room_name']}' after defeating {room['enemy']['name']}.")
                print_room_items(room)
                prompt_for_inventory(player)
                return True
            else:
                move_to_previous_room(player, previous_room)
                return False


def prompt_for_inventory(player):
    """
    Function to prompt the player for inventory interaction.
    """
    action = input("Do you want to open your inventory? (type 'i' to open, press any other key to continue): ").lower()
    if action == 'i':
        manage_inventory(player)
        break
    elif action:
        break
    else:
        print("That is not a valid input.")




def manage_inventory(player):
    """
    Function to manage the player's inventory.
    """
    while True:
        print_inventory_items(player["inventory"])
        equip_choice = input(
            "Do you want to use a healing potion ('h'), equip armor ('a') or sword ('s'), or press any other key to exit inventory: ").lower()
        if equip_choice == 'h':
            use_healing_potion(player)
        elif equip_choice == 'a':
            choose_armor_to_equip(player)
        elif equip_choice == 's':
            choose_sword_to_equip(player)
        else:
            break


def start_combat(player, enemy):
    """
    Function to handle the combat between the player and the enemy.
    """
    print(f"You have encountered a {enemy['name']}.")
    initial_choice = input("Do you want to engage the enemy? (yes/no): ").lower()

    if initial_choice == 'no':
        print("You chose to retreat to the previous room.")
        return False

    while True:
        print("\n--- Combat Status ---")
        print(f"{player['name']}'s Health: {calculate_total_health(player)}")
        print(f"{enemy['name']}'s Health: {enemy['health']}\n")

        action = input("Do you want to 'attack', 'retreat' or type 'i' to open inventory?: ").lower()

        if action == 'retreat':
            print("You chose to retreat to the previous room.")
            return False

        if action == 'i':
            manage_inventory(player)
            continue

        if action == 'attack':
            enemy["health"] -= calculate_total_damage(player)
            print(f"You dealt {calculate_total_damage(player)} damage to {enemy['name']}!")

            if enemy["health"] <= 0:
                print("You have won against this foe.")
                return True

            player["health"] -= enemy["damage"]
            print(f"The {enemy['name']} dealt {enemy['damage']} damage to you!")

            if calculate_total_health(player) <= 0:
                print("You have lost the battle but not the war.")
                print("You have lost, you can retry now or return to fight later with a better sword and armor.")
                return False

def move_to_previous_room(player, rooms, previous_room_name):
    """
    Function to move the player to the previous room.
    """
    if previous_room_name:
        previous_room = rooms[previous_room_name]
        print(f"You retreated from the current room and returned to '{previous_room['room_name']}'.")
        return previous_room_name
    else:
        print("There is no previous room to retreat to.")
        return None


# Example usage:

# Helper dictionaries for items, armors, and swords
#armors = {
    #"armor1": {"name": "Leather Armor", "multiplier": 1.2},
    #"armor2": {"name": "Iron Armor", "multiplier": 1.5}
#}

#swords = {
    #"sword1": {"name": "Short Sword", "multiplier": 1.1},
    #"sword2": {"name": "Long Sword", "multiplier": 1.3}
#}

# Sample player, inventory management functions
#player = {
    #"name": "Hero",
    #"health": 100,
    #"base_damage": 15,
    #"inventory": ["armor1", "sword1"],
    #"equipped_armors": [],
    #"equipped_sword": None
#}

#enemy = {
    #"name": "Goblin",
    #"health": 50,
    #"damage": 10
#}

# Sample room creation and combat simulation
#initial_room = create_room("Initial Chamber", enemy)
#previous_room = None  # No previous room initially

# Entering the initial room
#enter_room(player, initial_room, previous_room)



def interact_with_npc(player, npc):
    """
    This function handles the interaction between a player and an NPC, including dialogue and item listing.

    Args:
    player (dict): The dictionary containing player's attributes.
    npc (dict): The dictionary containing NPC's details.

    Returns:
    None
    """
    print(npc["dialogue"]["greeting"])

    if npc["inventory"]:
        print("Items for sale:")
        for item in npc["inventory"]:
            item_details = items[item["item_id"]]
            print(
                f"{item['item_id']}: {item_details['name']} (Quantity: {item['quantity']}, Price: {item_details['value']} gold)")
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

    for item in npc["inventory"]:
        if item["item_id"] == item_id:
            if item["quantity"] < quantity:
                print("NPC does not have enough quantity.")
                return False
            if player["gold"] < total_price:
                print("Player does not have enough gold.")
                return False

            # Update NPC inventory
            item["quantity"] -= quantity

            # Remove item from NPC inventory if quantity is zero
            if item["quantity"] == 0:
                npc["inventory"].remove(item)

            # Update player inventory
            player["gold"] -= total_price
            player["inventory"].append({"item_id": item_id, "quantity": quantity})

            print(f"Player bought {quantity} of {items[item_id]['name']}(s) for {total_price} gold.")
            return True

    print("Item not found in NPC's inventory.")
    return False


def choose_item_to_buy(player, npc):
    """
    This function allows the player to choose an item to buy from the NPC's inventory.

    Args:
    player (dict): The dictionary containing player's attributes.
    npc (dict): The dictionary containing NPC's details.
    """
    interact_with_npc(player, npc)
    choice = input("Enter the item ID you want to buy, or '0' to cancel: ").strip()

    if choice == '0':
        print("Purchase canceled.")
        return

    if choice not in [item["item_id"] for item in npc["inventory"]]:
        print("Invalid item ID. Purchase canceled.")
        return

    quantity = int(input("Enter the quantity you want to buy: "))

    if buy_item(player, npc, choice, quantity):
        print("Purchase successful!")
    else:
        print("Purchase failed.")
    print(f"Player's inventory after purchase: {player['inventory']}")
    print(f"NPC's inventory after purchase: {npc_001['inventory']}")
    print(f"Player's remaining gold: {player['gold']}")

def check_victory():
    """This function checks if the victory conditions are met."""
    # Assuming all items should be in the Reception room to win
    required_items = {}

    if #required_items == reception_items:
        return True
    return False


# This is the entry point of our program
def main():
    global current_room
    current_room = rooms["Reception"]

    # Main game loop
    while True:
        # Display game status (room description, inventory etc.)
        print_room(current_room)
        print_inventory_items(inventory)

        # Show the menu with possible actions and ask the player
        command = menu(current_room["exits"], current_room["items"], inventory)

        # Execute the player's command
        execute_command(command)
        if check_victory():
            print("")
            break



# Are we being run as a script? If so, run main().
# '__main__' is the name of the scope in which top-level code executes.
# See https://docs.python.org/3.4/library/__main__.html for explanation
if __name__ == "__main__":
    main()


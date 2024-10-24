from Village_west import rooms
from player_west import *
from items_west import *
from gameparser_west import *
from Interaction_west import dialogue , read_item ,trash_king

current_room = rooms["lobby"]
open_menu = True

def list_of_items(items):
    return ", ".join([item["name"] for item in items])

def list_of_npcs(npcs):
    return ", ".join([npc for npc in npcs])

def print_room_items(room):
    if room["items"]:
        print(f"\033[96mThere is {list_of_items(room['items'])} here.\033[0m")

def print_room_npcs(room):
    if room["npc"]:
        print(f"\033[96mYou see {list_of_npcs(room['npc'])} here.\033[0m")

def print_inventory_items(items):
    if items:
        print(f"\033[96mYou have {list_of_items(items)}.\033[0m")

def print_room(room):
    print(f"\033[96m\nCurrent location: {room['name'].upper()}\033[0m")
    print(f"\033[96m{room['description']}\033[0m")
    print_room_items(room)
    print_room_npcs(room)

def exit_leads_to(exits, direction):
    return rooms[exits[direction]]["name"]

def print_exit(direction, leads_to):
    print(f"GO {direction.upper()} to {leads_to}.")

def print_menu(exits, room_items, inv_items, room_npcs):
    global current_room
    print("You can:")
    for direction in exits:
        if current_room["name"] != "room":
            print_exit(direction, exit_leads_to(exits, direction))
        else:
            print("Go EAST to hallway.........")
    for item in room_items:
        print(f"TAKE {item['id'].upper()} to take {item['name']}.")
    for item in inv_items:
        print(f"DROP {item['id'].upper()} to drop your {item['name']}.")
    if room_npcs:
        print(f"TALK to interact with {list_of_npcs(room_npcs)}.")
    print("'read' + <item ID> to read item")
    print("'help' for commands")
    print("What do you want to do?")

def is_valid_exit(exits, chosen_exit):
    return chosen_exit in exits


def has_room_card():
    return any(item["id"] == "room_card" for item in inventory)

def has_key():
    return any(item["id"] == "dungeon_key" for item in inventory)


def execute_go(direction):
    global current_room

    if direction in current_room["exits"]:
        next_room_key = current_room["exits"][direction]

        # 如果目标房间是 room，则需要检查房卡
        if next_room_key == "room":
            if has_room_card():
                current_room = move(current_room["exits"], direction)
                print(f"\033[96mYou enter {current_room['name']}.\033[0m")
            else:
                print("\033[31mYou need a Room Card to enter this room.\033[0m")
        elif next_room_key == "dungeon":
            if has_key():
                current_room = move(current_room["exits"], direction)
                print(f"\033[96mYou enter {current_room['name']}.\033[0m")
            else:
                print("\033[31mYou need a key to enter this room.\033[0m")
        else:
            # 其他房间不需要房卡，可以直接进入
            current_room = move(current_room["exits"], direction)
            print(f"\033[96mYou enter {current_room['name']}.\033[0m")
    else:
        print("\033[31mYou cannot go there.\033[0m")


def execute_take(item_id):
    item = next((item for item in current_room["items"] if remove_punct(item["id"]) == ''.join(item_id)), None)
    if item:
        inventory.append(item)
        current_room["items"].remove(item)
    else:
        print(f"\033[31mYou cannot take {[''.join(item_id)]}.\033[0m")

def execute_drop(item_id):
    item = next((item for item in inventory if remove_punct(item["id"]) == ''.join(item_id)), None)
    if item:
        current_room["items"].append(item)
        inventory.remove(item)
    else:
        print("\033[31mYou cannot drop that.\033[0m")

def execute_talk(user_input):
    npc_name = parse_npc_name(user_input, current_room["npc"])
    if npc_name:
        dialogue(npc_name)
    else:
        print(f"There's no one named {''.join(user_input)} here to talk to.")


def execute_command(command):
    global open_menu
    if len(command) == 0:
        return
    if command[0] == "go":
        if len(command) > 1:
            execute_go(command[1])
        else:
            print("Go where?")
    elif command[0] == "take":
        if len(command) > 1:
            execute_take(command[1:])
        else:
            print("Take what?")
    elif command[0] == "drop":
        if len(command) > 1:
            execute_drop(command[1:])
        else:
            print("Drop what?")
    elif command[0] == "talk":
        if len(command) > 1:
            execute_talk(command[1:])
        else:
            print("Talk to who?")
    elif command[0] == "read":
        if len(command) > 1:
            read_item(command[1:])
        else:
            print("Which to read")
    elif command[0] == "help":
        show_help()
    elif command[0] == "menu":
        if open_menu:
            open_menu = False
        else:
            open_menu = True
    elif command[0] in ["exit", "quit"]:
        print("\033[96mThanks for playing!\033[0m")
        exit(0)
    else:
        print("\033[31mThis makes no sense.\033[0m")
        print("\033[31mType 'help' for help\033[0m")

def menu(exits, room_items, inv_items, room_npcs):
    global open_menu
    if open_menu == True:
        print_menu(exits, room_items, inv_items, room_npcs)
    user_input = input("> ")
    return normalise_input(user_input)

def move(exits, direction):
    return rooms[exits[direction]]

def show_help():
    print("\033[33mAvailable commands:\033[0m")
    print("\033[33m- exit, quit: Quit the game\033[0m")
    print("\033[33m- help: Show this help message\033[0m")
    print("\033[33m- type go + <direction> to move\033[0m")
    print("\033[33m- type talk + <name> to interact\033[0m")
    print("\033[33m- type talk + <name> to interact\033[0m")
    print("\033[33m- type read + <name> to read item (might be very helpful)\033[0m")
    print("\033[33m- type menu to close / open menu\033[0m")



def main():
    global open_menu
    required_items = {"shield", "golden_garbage", "best_sword"}
    while True:
        inventory_ids = {item["id"] for item in inventory}
        result = required_items.issubset(inventory_ids)
        if current_room["name"] == "theater" and result  :
            trash_king()
        if open_menu == True:
            print_room(current_room)
            print_inventory_items(inventory)
        command = menu(current_room["exits"], current_room["items"], inventory, current_room["npc"])
        execute_command(command)


if __name__ == "__main__":
    main()

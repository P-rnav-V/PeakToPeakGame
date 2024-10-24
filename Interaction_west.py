import random
import string
import time
import sys
from NPC_dialogue import *
from player_west import inventory
from NPC_state import npc_state
from items_west import *

def typing_print(text, speed=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def remove_punct(text):
    return ''.join(char for char in text if char not in string.punctuation)

def remove_spaces(text):
    return text.strip()

def normalise_input(user_input):
    text = remove_punct(user_input)
    text = remove_spaces(text)
    return text.lower()

def display_options(options, used_options):
    for key, option in options.items():
        if key not in used_options:
            print(f"{key}. {option}")

def handle_leave(reply, color_code="\033[92m"):
    typing_print(f"{color_code}{reply}\033[0m")

def handle_reply(npc_name, reply, color_code="\033[92m"):
    typing_print(f"{color_code}{npc_name.capitalize()}: {reply}\033[0m")

def show_help():
    typing_print("\033[33mAvailable commands:\033[0m")
    typing_print("\033[33m- help: Show this help message\033[0m")
    typing_print("\033[33m- help: type numbers to choose options\033[0m")

def update_npc_state(npc_name, option_key):
    if npc_name == "receptionist" and option_key == "2":
        npc_state[npc_name]["room_key_given"] = True
    elif npc_name == "anxious_can" and option_key in ["4","7"]:
        npc_state[npc_name]["talk"] = True
    elif npc_name == "archimecan" and option_key == "8":
        npc_state[npc_name]["talk"] = True
    elif npc_name == "greedy_can" and option_key == "5":
        npc_state[npc_name]["given_shield"] = True

def should_change_option(npc_name, option_key):
    if npc_name == "receptionist" and option_key == "2":
        return npc_state[npc_name]["room_key_given"]
    elif npc_name == "greedy_can" and option_key == "5":
        return npc_state[npc_name]["given_shield"]
    return False

def dialogue(npc_name, current_dialogue=None):
    used_options = set()
    special_npcs = ["trash_can"]
    item_npcs =["receptionist","greedy_can"]

    if current_dialogue is None:
        current_dialogue = npc_dialogue.get(npc_name)

    if not current_dialogue:
        print(f"\033[31mThere is no NPC named {npc_name}.\033[0m")
        return None

    if npc_name not in item_npcs and npc_name in npc_state and npc_state[npc_name]["talk"] == True:
        print(f"\033[92m{npc_name}: ......\033[0m")
        print("\033[96mHe just looks at you silently and doesn't say anything\033[0m")
        return None

    is_special_npc = npc_name in special_npcs
    color_code = "\033[96m" if is_special_npc else "\033[92m"

    typing_print(f"{color_code}{npc_name.capitalize()}: {current_dialogue['intro']}\033[0m")

    filtered_responses = {k: v for k, v in current_dialogue["responses"].items() if not should_change_option(npc_name, k)}

    while True:
        display_options(filtered_responses, used_options)

        player_input = normalise_input(input("Please choose your option: "))

        if player_input == 'help':
            show_help()
            continue

        if player_input not in filtered_responses:
            print("\033[31mPlease choose between the given options.\033[0m")
            continue

        if player_input in used_options:
            print("\033[31mYou have already chosen that option.\033[0m")
            continue

        used_options.add(player_input)

        reply = current_dialogue["replies"][player_input]

        update_npc_state(npc_name, player_input)

        if npc_name == "receptionist" and player_input == "2":
            handle_reply(npc_name, reply, color_code)
            if not any(item["id"] == "room_card" for item in inventory):
                inventory.append(room_card)  # 将房卡添加到玩家物品栏
                typing_print("\033[93mYou received a Room Card!\033[0m")
        elif npc_name == "archimecan" and player_input == "5":
            inventory.append(dungeon_key)
            typing_print("\033[93mYou received a dungeon key!\033[0m")
            typing_print("\033[92mI was a part of the team from the King of trash can,\n"
                         "However I was banished here for questioning the king\n"
                         "I can no longer defy the king, but you still can!\n"
                         "take this key, find the dungeon, there will be item that you needed\033[0m")
        elif npc_name == "greedy_can" and player_input == "5":
            handle_reply(npc_name, reply, color_code)
            if not any(item["id"] == "shield" for item in inventory):
                inventory.append(shield)
                typing_print("\033[93mYou received a shield!\033[0m")

        elif isinstance(reply, str) and reply.startswith("leave"):
            leave_text = reply[6:].strip()
            handle_leave(leave_text, color_code)
            return None

        elif isinstance(reply, list):
            chosen_reply = random.choice(reply)
            handle_reply(npc_name, chosen_reply, color_code)
        else:
            handle_reply(npc_name, reply, color_code)

        if "follow_up" in current_dialogue and player_input in current_dialogue["follow_up"]:
            follow_up_dialogue = current_dialogue["follow_up"][player_input]
            return dialogue(npc_name, follow_up_dialogue)

def read_item(item_id):
    item = next((item for item in inventory if remove_punct(item["id"]) == ''.join(item_id)), None)
    if item:
        for i,dictionary in enumerate(inventory):
            if normalise_input(dictionary["id"]) == normalise_input(item_id):
                typing_print(f"\033[96m{inventory[i]['description']}\033[0m")
    else:
        typing_print("\033[31mYou can only read item in inventory\033[0m")


def boss_dialogue(npc_name, current_dialogue=None):
    used_options = set()

    if current_dialogue is None:
        current_dialogue = king_dialogue.get(npc_name)

    if not current_dialogue:
        print(f"\033[31mThere is no NPC named {npc_name}.\033[0m")
        return None

    color_code = "\033[93m"

    typing_print(f"{color_code}{npc_name.capitalize()}: {current_dialogue['intro']}\033[0m")

    filtered_responses = current_dialogue["responses"]

    while True:
        display_options(filtered_responses, used_options)

        player_input = normalise_input(input("Please choose your option: "))

        if player_input not in filtered_responses:
            print("\033[31mPlease choose between the given options.\033[0m")
            continue

        if player_input in used_options:
            print("\033[31mYou have already chosen that option.\033[0m")
            continue

        used_options.add(player_input)

        reply = current_dialogue["replies"][player_input]

        if isinstance(reply, str) and reply.split()[0].lower() == "fight":
            print(f"{color_code}The battle begins!\033[0m")
            return None

        elif isinstance(reply, str):
            handle_reply(npc_name, reply, color_code)

        if "follow_up" in current_dialogue and player_input in current_dialogue["follow_up"]:
            follow_up_dialogue = current_dialogue["follow_up"][player_input]
            return boss_dialogue(npc_name, follow_up_dialogue)

def trash_king():
    for i in range(3):
        print("\033[31m------warning-----\033[0m")
        time.sleep(1)
    print("\033[31m-/-~--W@RnINg$*-%-\033[0m")
    time.sleep(1)
    print("\033[31mwith a loud bang, a trash can made with gold appeared\033[0m")
    time.sleep(1)
    print("\033[31mIt is the King Of Trash Can\033[0m")
    boss_dialogue("King_of_trash_can")
    #combat function here
    print("\033[31m---------------------combat goes here-------------------\033[0m")
    print("\033[31m----------------village west finnish here----------------\033[0m")
    print("\033[31m################type exit to end game#####################\033[0m")
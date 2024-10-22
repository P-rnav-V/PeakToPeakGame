import random
import string
from NPC_dialogue import *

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
    print(f"{color_code}{reply}\033[0m")

def handle_reply(npc_name, reply, color_code="\033[92m"):
    print(f"{color_code}{npc_name.capitalize()}: {reply}\033[0m")

def show_help():
    print("\033[33mAvailable commands:\033[0m")
    print("\033[33m- exit, quit: Quit the game\033[0m")
    print("\033[33m- help: Show this help message\033[0m")
    print("\033[33m- help: type numbers to choose options\033[0m")

def dialogue(npc_name, current_dialogue=None):
    special_npcs = ["trash_can"]
    used_options = set()

    if current_dialogue is None:
        current_dialogue = npc_dialogue.get(npc_name)

    if not current_dialogue:
        print(f"\033[31mThere is no NPC named {npc_name}.\033[0m")
        return

    is_special_npc = npc_name in special_npcs
    color_code = "\033[96m" if is_special_npc else "\033[92m"

    if is_special_npc:
        print(f"{color_code}{current_dialogue['intro']}\033[0m")
    else:
        print(f"{color_code}{npc_name.capitalize()}: {current_dialogue['intro']}\033[0m")

    while True:
        display_options(current_dialogue['responses'], used_options)

        player_input = normalise_input(input("Please choose your option: "))

        if player_input == 'help':
            show_help()
            continue

        if player_input not in current_dialogue["responses"]:
            print("\033[31mPlease choose between the given options.\033[0m")
            print("\033[31mType 'help' for help\033[0m")
            continue

        if player_input in used_options:
            print("\033[31mYou have already chosen that option.\033[0m")
            print("\033[31mType 'help' for help\033[0m")
            continue

        used_options.add(player_input)

        reply = current_dialogue["replies"][player_input]

        if isinstance(reply, str) and reply.startswith("leave"):
            leave_text = reply[6:].strip()
            handle_leave(leave_text, color_code)
            break

        elif isinstance(reply, list):
            chosen_reply = random.choice(reply)
            handle_reply(npc_name, chosen_reply, color_code)
        else:
            handle_reply(npc_name, reply, color_code)

        if "follow_up" in current_dialogue and player_input in current_dialogue["follow_up"]:
            follow_up_dialogue = current_dialogue["follow_up"][player_input]
            dialogue(npc_name, follow_up_dialogue)
            break


import json
import random
import string
import time
import sys
from player_west import inventory
from NPC_state import npc_state
from items_west import *
import os
from dialogue_king import king_dialogue

BASE_PATH = ""
file_name = "dialogue.json"


def load_dialogue_file(file_name):
    file_path = os.path.join(BASE_PATH, file_name)
    try:
        with open(file_path, encoding="utf-8") as f:
            dialogue_data = json.load(f)
            return dialogue_data
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found in {BASE_PATH}.")
        return None
    except json.JSONDecodeError as e:
        print(f"Error: Failed to decode JSON from '{file_name}': {e}")
        return None

dialogue_data = load_dialogue_file(file_name)
npc_dialogue = dialogue_data.get("npc_dialogue", {}) if dialogue_data else {}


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
    for idx, option in enumerate(options, 1):
        if idx not in used_options:
            print(f"{idx}. {option['text']}")


def handle_reply(npc_name, reply, color_code="\033[92m"):
    typing_print(f"{color_code}{npc_name.capitalize()}: {reply}\033[0m")

def show_help():
    typing_print("\033[33mAvailable commands:\033[0m")
    typing_print("\033[33m- help: Show this help message\033[0m")
    typing_print("\033[33m- help: type numbers to choose options\033[0m")


def should_change_option(npc_name, option_key, branch=None):

    if npc_name == "receptionist" and option_key == "2":
        return npc_state.get(npc_name, {}).get("room_key_given", False)

    if npc_name == "greedy_can" and branch == "greedy_followup" and option_key == "2":
        return npc_state.get(npc_name, {}).get("shield_given", False)

    return False

silent_npcs_after_farewell = ["archimecan", "anxious_can"]

def update_npc_state(npc_name, option_key):
    try:
        selected_option = npc_dialogue[npc_name]["options"][int(option_key) - 1]

    except:
        selected_option = {
                                    "text": "Goodbye.",
                                    "response": "leave ...",
                                    "farewell": True
                                }

    state_update = selected_option.get("state_update", {})
    if npc_name in silent_npcs_after_farewell:
        npc_state.setdefault(npc_name, {})["talk"] = False

    for key, value in state_update.items():
        npc_state.setdefault(npc_name, {})[key] = value


def add_to_inventory(item_id):
    if not any(item["id"] == item_id for item in inventory):
        item = globals().get(item_id)
        if item:
            inventory.append(item)
            typing_print(f"\033[93mYou received a {item['name']}!\033[0m")

def dialogue(npc_name, current_dialogue=None, previous_dialogue=None, branch=None):
    if npc_state.get(npc_name, {}).get("talk", True) == False:
        print(f"\033[92m{npc_name}: ......\033[0m")
        print("\033[96mThey just look at you silently and don't say anything.\033[0m")
        return None

    used_options = set()
    special_npcs = ["trash_can"]
    item_npcs = ["receptionist", "greedy_can"]

    if current_dialogue is None:
        current_dialogue = npc_dialogue.get(npc_name)

    if not current_dialogue:
        print(f"\033[31mThere is no NPC named {npc_name}.\033[0m")
        return None

    is_special_npc = npc_name in special_npcs
    color_code = "\033[96m" if is_special_npc else "\033[92m"

    if 'greeting' in current_dialogue:
        typing_print(f"{color_code}{npc_name.capitalize()}: {current_dialogue['greeting']}\033[0m")
    elif 'response' in current_dialogue:
        typing_print(f"{color_code}{npc_name.capitalize()}: {current_dialogue['response']}\033[0m")
    else:
        print(f"\033[31mDialogue error: No greeting or response for {npc_name}.\033[0m")

    filtered_responses = [
        option for idx, option in enumerate(current_dialogue["options"], 1)
        if not should_change_option(npc_name, str(idx), branch)
    ]

    while True:
        display_options(filtered_responses, used_options)
        player_input = normalise_input(input("Please choose your option: "))

        if player_input == 'help':
            show_help()
            continue

        try:
            choice = int(player_input)
            if choice < 1 or choice > len(filtered_responses):
                raise ValueError()
        except ValueError:
            print("\033[31mPlease choose between the given options.\033[0m")
            continue

        if choice in used_options:
            print("\033[31mYou have already chosen that option.\033[0m")
            continue

        selected_option = filtered_responses[choice - 1]
        used_options.add(choice)

        reply = selected_option.get("response")

        if "inventory_add" in selected_option:
            add_to_inventory(selected_option["inventory_add"])
            if npc_name not in ["archimecan"]:
                update_npc_state(npc_name, str(choice))
        if reply:
            handle_reply(npc_name, reply, color_code)

        if "next" in selected_option:
            branch = selected_option["next"]
            return dialogue(npc_name, current_dialogue.get("branches", {}).get(branch), current_dialogue, branch)

        elif "goback" in selected_option:
            if previous_dialogue:
                return dialogue(npc_name, previous_dialogue)
            else:
                print("\033[31mYou cannot go back from here.\033[0m")
                continue

        elif "farewell" in selected_option:
            update_npc_state(npc_name, str(choice))
            return None


from dialogue_king import king_dialogue

def boss_dialogue():
    # Initialize used options set
    used_options = set()

    # Load current dialogue for the King of Trash Can
    current_dialogue = king_dialogue["King_of_trash_can"]

    # Display the intro message
    typing_print(f"\033[93mKing of Trash Can: {current_dialogue['intro']}\033[0m")

    while True:
        # Display available responses
        for key, value in current_dialogue["responses"].items():
            print(f"{key}. {value}")

        player_input = normalise_input(input("Please choose your option (number): "))

        # Validate player input
        if player_input not in current_dialogue["responses"]:
            print("\033[31mPlease choose a valid option number.\033[0m")
            continue

        if player_input in used_options:
            print("\033[31mYou have already chosen that option.\033[0m")
            continue

        used_options.add(player_input)

        # Get the reply based on player's choice
        reply = current_dialogue["replies"][player_input]

        if reply.lower().startswith("fight"):
            print(f"\033[93m{reply}\033[0m")
            print(f"\033[93mThe battle begins!\033[0m")
            return None

        # Handle the reply
        handle_reply("King_of_trash_can", reply, "\033[93m")

        # Check if there are follow-up dialogues
        if "follow_up" in current_dialogue and player_input in current_dialogue["follow_up"]:
            follow_up_dialogue = current_dialogue["follow_up"][player_input]
            current_dialogue = follow_up_dialogue
            typing_print(f"\033[93mKing of Trash Can: {follow_up_dialogue['intro']}\033[0m")



def display_health_bar(current_hp, max_hp, bar_length=20):
    health_ratio = current_hp / max_hp
    filled_length = int(bar_length * health_ratio)
    bar = '▓' * filled_length + '-' * (bar_length - filled_length)
    return f"[{bar}] {current_hp}/{max_hp}"


def battle_with_king():
    player_color = "\033[34m"
    king_color = "\033[93m"
    npc_color = "\033[92m"
    reset_color = "\033[0m"

    player_max_hp = 301
    player_hp = player_max_hp
    king_max_hp = 999
    king_hp = king_max_hp
    king_phase = 1
    player_attack_count = 0
    king_damage = 100
    damage = 300
    npc_L = 900
    npc_M = 1500

    king_taunts = [
        "Ha! That didn't even hurt!",
        "Is that all you've got, mortal?",
        "You think you can defeat me?",
        "Foolish human, prepare to face my wrath!",
        "Your resistance is futile!",
        "This is just the beginning of your end!",
        "You’re nothing but trash before me!"
    ]

    print(f"{king_color}You encountered the King of Trash Can, the battle begins!{reset_color}")

    while player_hp > 0 and king_hp > 0:
        print("\n" + "=" * 40)
        print(f"{player_color}Your Health: {display_health_bar(player_hp, player_max_hp)}{reset_color}")
        print(f"{king_color}King's Health: {display_health_bar(king_hp, king_max_hp)}{reset_color}")
        print("=" * 40)

        action = normalise_input(input("Enter 'attack' to continue fighting: "))

        if action != "attack":
            print(f"{player_color}Focus on the battle!{reset_color}")
            continue

        player_attack_count += 1

        if player_attack_count == 3 and king_phase == 1:
            king_hp = 0
            print(f"{king_color}King's Health: {display_health_bar(king_hp, king_max_hp)}{reset_color}")
            time.sleep(1)
            print(f"{player_color}You unleashed a powerful critical hit, dealing 1000 damage!{reset_color}")
            print(f"{king_color}The King of Trash Can stumbles, his health is completely drained...{reset_color}")
            king_phase = 2
            king_max_hp = 150
            king_hp = 0
            print(f"{king_color}The King of Trash Can begins to regenerate!{reset_color}")
            for i in range(0, king_max_hp + 1, 10):
                king_hp = i
                print(f"{king_color}King's Health: {display_health_bar(king_hp, king_max_hp)}{reset_color}")
                time.sleep(0.3)
            king_hp = king_max_hp
            king_max_hp = 99999
            king_hp = king_max_hp
            print(
                f"\n{king_color}The King has fully regenerated to his second form! His power has increased!{reset_color}")

            player_hp = 1
            print(f"{player_color}Your Health: {display_health_bar(player_hp, player_max_hp)}{reset_color}")
            print(f"{king_color}King's Health: {display_health_bar(king_hp, king_max_hp)}{reset_color}")
            print(
                f"{king_color}The King unleashes a powerful strike, leaving you at the brink of defeat with 1 HP!{reset_color}")
            print(
                f"{npc_color}At this moment, your other trash can allies rush forward to shield you from further attacks!{reset_color}")
            print(f"{npc_color}Your allies now stand between you and the King, ready to fight!{reset_color}")

        else:
            king_hp -= damage
            print(f"{player_color}You attacked the King of Trash Can, dealing {damage} damage.{reset_color}")

        if king_phase == 1:
            taunt = random.choice(king_taunts)
            print(f"{king_color}King of Trash Can: {taunt}{reset_color}")
            player_hp -= king_damage
            print(f"{king_color}The King attacked you, dealing {king_damage} damage.{reset_color}")

        elif king_phase == 2:
            damage += 1000
            npc_L += 1000
            npc_M += 2000
            print(f"{npc_color}Your allies block the King's attack, protecting you from harm!{reset_color}")
            npcs = ["Self-Esteem Trash Can", "Philosophy Trash Can", "Riddle Trash Can", "Greedy Trash Can",
                    "Strict Trash Can"]
            for npc in npcs:
                if king_hp > 0:
                    npc_damage = random.randint(npc_L, npc_M)
                    king_hp -= npc_damage
                    print(f"{npc_color}{npc} attacks the King, dealing {npc_damage} damage.{reset_color}")
                    time.sleep(0.5)
                else:
                    print(f"{npc_color}The King of Trash Can has fallen! You and your allies have won!{reset_color}")
                    break

    if player_hp > 0 and king_hp <= 0:
        print(
            f"\n{npc_color}You and your trash can friends defeated the King of Trash Can! Victory is yours!{reset_color}")


def trash_king():
    for i in range(3):
        print("\033[31m------warning-----\033[0m")
        time.sleep(1)
    print("\033[31m-/-~--W@RnINg$*-%-\033[0m")
    time.sleep(1)
    print("\033[31mwith a loud bang, a trash can made with gold appeared\033[0m")
    time.sleep(1)
    print("\033[31mIt is the King Of Trash Can\033[0m")
    boss_dialogue()
    battle_with_king()
    print("\033[31m----------------village west finish here----------------\033[0m")
    print("\033[31m################type exit to end game#####################\033[0m")

def read_item(item_id):
    item = next((item for item in inventory if remove_punct(item["id"]) == ''.join(item_id)), None)
    if item:
        for i,dictionary in enumerate(inventory):
            if normalise_input(dictionary["id"]) == normalise_input(item_id):
                typing_print(f"\033[96m{inventory[i]['description']}\033[0m")
    else:
        typing_print("\033[31mYou can only read item in inventory\033[0m")

dialogue("dialogue_garron")

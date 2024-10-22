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

def dialogue(npc_name, current_dialogue=None):
    Dialogue_item = ["trash_can"]

    if current_dialogue is None:
        current_dialogue = npc_dialogue.get(npc_name)

    if not current_dialogue:
        print(f"\033[31mThere is no NPC named {npc_name}.\033[0m")
        return

    if npc_name not in Dialogue_item:

        print(f"\033[92m{npc_name.capitalize()}: {current_dialogue['intro']}\033[0m")

        while True:
            for key, option in current_dialogue['responses'].items():
                print(f"{key}. {option}")

            player_input = normalise_input(input("Please choose your option: "))
            if current_dialogue["replies"][player_input] == "leave":
                print(f"\033[92m{npc_name.capitalize()}: {current_dialogue["replies"][player_input]}\033[0m")
                break

            if player_input in current_dialogue["replies"]:
                reply = current_dialogue["replies"][player_input]
                print(f"\033[92m{npc_name.capitalize()}: {reply}\033[0m")



                if "follow_up" in current_dialogue and player_input in current_dialogue["follow_up"]:
                    follow_up_dialogue = current_dialogue["follow_up"][player_input]
                    dialogue(npc_name, follow_up_dialogue)

            elif player_input == 'help':
                print("\033[33mAvailable commands:\033[0m")
                print("\033[33m- exit, quit: Quit the game\033[0m")
                print("\033[33m- TBD\033[0m")

            else:
                print("\033[31mPlease choose between the given options.\033[0m")
                print("\033[31mType 'help' for help.\033[0m")
    else:
        print(f"\033[96m {current_dialogue['intro']}\033[0m")

        while True:
            for key, option in current_dialogue['responses'].items():
                print(f"{key}. {option}")

            player_input = normalise_input(input("Please choose your option: "))
            if current_dialogue["replies"][player_input] == "leave":
                print(f"\033[96m {current_dialogue["replies"][player_input]}\033[0m")
                break

            if player_input in current_dialogue["replies"]:
                reply = current_dialogue["replies"][player_input]
                print(f"\033[96m {reply}\033[0m")

                if "follow_up" in current_dialogue and player_input in current_dialogue["follow_up"]:
                    follow_up_dialogue = current_dialogue["follow_up"][player_input]
                    dialogue(npc_name, follow_up_dialogue)

            elif player_input == 'help':
                print("\033[33mAvailable commands:\033[0m")
                print("\033[33m- exit, quit: Quit the game\033[0m")
                print("\033[33m- TBD\033[0m")

            else:
                print("\033[31mPlease choose between the given options.\033[0m")
                print("\033[31mType 'help' for help.\033[0m")



dialogue("receptionist")
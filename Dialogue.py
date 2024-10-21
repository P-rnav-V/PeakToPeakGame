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

def dialogue(npc_name):
    if npc_name in npc_dialogue:
        npc = npc_dialogue[npc_name]
        print(f"\033[92m{npc_name}: {npc['intro']}\033[0m")

        while True:
            print(f"{npc_name}: {npc['responses']}")
            player_input = normalise_input(input("please choose your options:"))
            if player_input in npc["replies"]:
                print(f"\033[92m{npc_name}: {npc['replies'][player_input]}\033[0m")
                if npc['replies'][player_input] =="leave":
                    break

            elif player_input == 'help':
                print("\033[33mAvailable commands:\033[0m")
                print("\033[33m- north, south, east, west: Move in a direction\033[0m")
                print("\033[33m- pick <item>: Pick up an item from the room\033[0m")
                print("\033[33m- exit, quit: Quit the game\033[0m")
                print("\033[33m- TBD\033[0m")
                pass
            else:

                print("\033[31mPlease choose between options given\033[0m")
                print("\033[31mType 'help' for help\033[0m")

    else:
        print(f"there are no {npc_name} nemed NPC。")


dialogue("trash_can")
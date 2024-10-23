from player import load_player, save_player
from locations import load_locations, move_player
from npcs import load_npcs, talk_to_npc
from dialogue import load_dialogue
from quest import load_quest, show_quests
import os
import json


# Load essential game data from external modules
# Player-specific data (e.g., location, inventory)
player_data = load_player()
locations_data = load_locations()     # Information about the game locations
npcs_data = load_npcs()               # Data related to non-player characters (NPCs)
# Predefined dialogues for interacting with NPCs
dialogue_data = load_dialogue()
quest_data = load_quest()


def clear_console():
    """
    Clears the console screen based on the operating system.
    Windows uses 'cls' while macOS/Linux uses 'clear'.
    This helps maintain a clean interface for the player.
    """
    if os.name == 'nt':  # Check if the OS is Windows
        os.system('cls')
    else:  # For macOS/Linux systems
        os.system('clear')


def restart_game():
    """
    Resets the player's data to the initial state by loading data from a predefined JSON file.
    Overwrites the current player data with this initial state and restarts the game loop.
    """
    # Load initial player data from a file
    with open("json/initial_player_data.json", "r", encoding='utf-8') as f:
        initial_player_data = json.load(f)

    confirmation = input(
        "Are you sure you want to restart the game? (Yes or No): ")
    if confirmation.lower() == "yes":
        # Overwrite the current player data with the initial state
        with open("json/player_data.json", "w", encoding='utf-8') as f:
            json.dump(initial_player_data, f, indent=4)

        print("\nThe game has been restarted!\n")

        # Restart the game loop with reset data
        main_game_loop()
    
    else:
        print("\nThe game has not gbeen restarted!\n")
        main_game_loop()


def process_command(command, player_data, locations_data, npcs_data):
    """
    Processes player input commands and executes the corresponding game action.
    Supports movement commands, NPC interactions, and other valid game actions.

    Args:
        command (str): The player's input command.
        player_data (dict): Current state of the player (e.g., location, inventory).
        locations_data (list): Information about all locations in the game.
        npcs_data (list): Data related to NPCs available in the game.
    """
    directions = ['north', 'south', 'east', 'west', 'in',
                  'out', 'up', 'down']  # Valid movement directions

    # Check if the command is for interacting with an NPC
    if command.startswith("talk to "):
        npc_name = command.split("talk to ")[1]  # Extract the NPC's name
        # Debugging statement for NPC interaction
        print(f"Trying to talk to {npc_name}")
        talk_to_npc(npc_name, player_data, npcs_data,
                    dialogue_data, locations_data, quest_data)

    # Check if the command is a movement command ("go [direction]" or just a direction)
    elif command.startswith("go "):
        direction = command.split()[1]
        # Move the player in the specified direction
        move_player(direction, player_data, locations_data)
    elif command in directions:
        # Handle direction-only commands
        move_player(command, player_data, locations_data)

    else:
        # If the command is not recognized, prompt the player to try again
        print("Invalid command, try again.")
        input("\n(Press Enter to continue...)\n")


def display_location_info(player_data, locations_data, npcs_data):
    """
    Displays information about the player's current location, including the description,
    possible movement directions, and any NPCs present.

    Args:
        player_data (dict): Current state of the player.
        locations_data (list): Information about all locations.
        npcs_data (list): Data related to NPCs present in the game.
    """
    clear_console()  # Clear the console to provide a fresh view of the current location

    # Get the player's current location ID
    current_location = player_data['location_id']
    # Find location details by ID
    location = next(
        loc for loc in locations_data if loc['id'] == current_location)

    # Display the location's name and description
    print("\n------------")
    print(f"{location['name'].upper()}")
    print("------------")
    print(location['description'], "\n")

    # Show available movement directions if any
    if 'directions' in location:
        for direction, connected_location in location['directions'].items():
            # Find the name of the connected location and display it with the corresponding direction
            connected_location_name = next(
                loc for loc in locations_data if loc['id'] == connected_location)['name']
            print(f"Go {direction.capitalize()} to {connected_location_name}")

    # Display NPCs present in the location (by name if known, otherwise by title)
    if 'npcs' in location and location['npcs']:
        for npc_id in location['npcs']:
            npc = next(n for n in npcs_data if n['id'] == npc_id)
            if npc['id'] in player_data.get('known_npcs', []):
                print(f"Talk to {npc['name']}")  # Display known NPC by name
            else:
                # Display unknown NPC by title
                print(f"Talk to {npc['title']}")

    # Show additional options for the player
    print("\nShow Quests")
    print("\nRestart")
    print("Save\n")
    print("Quit\n")


def main_game_loop():
    """
    The main game loop that continuously processes player commands
    until the player chooses to quit or restart the game.
    """
    global player_data  # Ensure we are using the global player_data variable
    player_data = load_player()  # Reload player data when the game starts

    while True:
        # Display current location information to the player
        display_location_info(player_data, locations_data, npcs_data)

        # Get and process player commands
        command = input("What do you want to do? ").strip().lower()

        # Handle player commands: save the game, quit, restart, or execute actions
        if command == "save" or command == "s":
            save_player(player_data)  # Save the current player state
        elif command == "quit" or command == "q":
            print("Thanks for playing!")  # Exit the game loop
            break
        elif command == "restart" or command == "r":
            restart_game()  # Restart the game from the initial state
            break  # Exit the loop for a clean restart
        elif command == "show quests" or command == "quests":
            show_quests(player_data, quest_data)
        else:
            process_command(command, player_data, locations_data,
                            npcs_data)  # Handle other game actions


# Start the game by invoking the main game loop when the script is executed directly
if __name__ == "__main__":
    main_game_loop()

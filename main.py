from player import load_player, save_player
from npcs import load_npcs, talk_to_npc
from dialogue import load_dialogue
from quest import load_quest, show_quests
from map import load_map
from locations import move_player  
import os, json

# Load essential game data from external modules
player_data = load_player()  # Player-specific data (e.g., location, inventory)
npcs_data = load_npcs()      # Data related to non-player characters (NPCs)
dialogue_data = load_dialogue()  # Predefined dialogues for interacting with NPCs
quest_data = load_quest()     # Quest data for the game
current_map_data = load_map(player_data['current_map'])  # Load the current map


def clear_console():
    """Clears the console screen based on the operating system."""
    if os.name == 'nt':  # Check if the OS is Windows
        os.system('cls')
    else:  # For macOS/Linux systems
        os.system('clear')


def restart_game():
    """Resets the player's data and restarts the game."""
    with open("json/initial_player_data.json", "r", encoding='utf-8') as f:
        initial_player_data = json.load(f)

    confirmation = input("Are you sure you want to restart the game? (Yes or No): ")
    if confirmation.lower() == "yes":
        with open("json/player_data.json", "w", encoding='utf-8') as f:
            json.dump(initial_player_data, f, indent=4)
        print("\nThe game has been restarted!\n")
        main_game_loop()
    else:
        print("\nThe game has not been restarted!\n")


def process_command(command, player_data, current_map_data, npcs_data):
    """Processes player input commands and executes the corresponding game action."""
    directions = ['north', 'south', 'east', 'west', 'in', 'out', 'up', 'down']

    # Check for interacting with NPCs
    if command.startswith("talk to "):
        npc_name = command.split("talk to ")[1]
        talk_to_npc(npc_name, player_data, npcs_data, dialogue_data, current_map_data, quest_data)

    # Check for movement commands ("go [direction]" or just a direction)
    elif command.startswith("go "):
        direction = command.split()[1]
        new_map_data = move_player(direction, player_data, current_map_data)
        return new_map_data
    elif command in directions:
        new_map_data = move_player(command, player_data, current_map_data)
        return new_map_data

    else:
        print("Invalid command, try again.")
        input("\n(Press Enter to continue...)\n")

    return current_map_data


def display_location_info(player_data, current_map_data, npcs_data):
    """
    Displays information about the player's current location, including the description,
    possible movement directions, and any NPCs present.
    
    Args:
        player_data (dict): Current state of the player.
        current_map_data (dict): Information about all locations in the current map.
        npcs_data (list): Data related to NPCs present in the game.
    """
    clear_console()  # Clear the console to provide a fresh view of the current location

    # Get the player's current location ID
    current_location = player_data['location_id']
    # Find location details by ID
    location = current_map_data[current_location]

    # Display the location's name and description
    print("\n------------")
    print(f"{location['name'].upper()}")
    print("------------")
    print(location['description'], "\n")

    # Show available movement directions if any
    if 'directions' in location:
        for direction, connected_location in location['directions'].items():
            # If connected_location is a dictionary, it indicates a map transition
            if isinstance(connected_location, dict):
                print(f"Go {direction.capitalize()} to enter a new area.")
            else:
                # Handle locations within the same map and add error handling
                try:
                    connected_location_name = current_map_data[connected_location]['name']
                    print(f"Go {direction.capitalize()} to {connected_location_name}")
                except KeyError:
                    # If the location is not implemented, show an error message
                    print(f"Go {direction.capitalize()} to an area not yet implemented.")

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
    print("Restart")
    print("Save\n")
    print("Quit\n")


def main_game_loop():
    """Main game loop that continuously processes player commands."""
    global player_data
    global current_map_data

    player_data = load_player()  # Reload player data when the game starts
    current_map_data = load_map(player_data['current_map'])  # Load the initial map

    while True:
        display_location_info(player_data, current_map_data, npcs_data)
        
        # Get and process player commands
        command = input("What do you want to do? ").strip().lower()

        if command == "save" or command == "s":
            save_player(player_data)
        elif command == "quit" or command == "q":
            print("Thanks for playing!")
            break
        elif command == "restart" or command == "r":
            restart_game()
            break
        elif command == "show quests" or command == "quests":
            show_quests(player_data, quest_data)
        else:
            # Process movement or other commands
            new_map_data = process_command(command, player_data, current_map_data, npcs_data)
            if new_map_data != current_map_data:
                current_map_data = new_map_data  # Update to the new map if the player moved

if __name__ == "__main__":
    # Start the game by invoking the main game loop
    main_game_loop()

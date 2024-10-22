from player import load_player, save_player, show_inventory
from locations import load_locations, move_player
from npcs import load_npcs, talk_to_npc
from dialogue import load_dialogue, start_conversation  # Import dialogue functions
import os, json


# Load the game data
player_data = load_player()
locations_data = load_locations()
npcs_data = load_npcs()
dialogue_data = load_dialogue()  # Load dialogue data


def clear_console():
    if os.name == 'nt':  # Windows
        os.system('cls')
    else:  # macOS/Linux
        os.system('clear')
        
        

def restart_game():
    # Load the initial player data from the initial state file
    with open("json/initial_player_data.json", "r", encoding='utf-8') as f:
        initial_player_data = json.load(f)
    
    # Overwrite the current player data with the initial state
    with open("json/player_data.json", "w", encoding='utf-8') as f:
        json.dump(initial_player_data, f, indent=4)

    print("\nThe game has been restarted!\n")
    
    # Start the game loop again with the reset data
    main_game_loop()


def process_command(command, player_data, locations_data, npcs_data):
    directions = ['north', 'south', 'east', 'west', 'in', 'out', 'up', 'down']

    # Check for "talk to NPC" command
    if command.startswith("talk to "):
        npc_name = command.split("talk to ")[1]
        print(f"Trying to talk to {npc_name}")  # Debugging statement
        talk_to_npc(npc_name, player_data, npcs_data, dialogue_data, locations_data)
    
    # Check for "go [direction]" or just direction
    elif command.startswith("go "):
        direction = command.split()[1]
        move_player(direction, player_data, locations_data)
    elif command in directions:
        move_player(command, player_data, locations_data)

    else:
        print("Invalid command, try again.")
        input("\n(Press Enter to continue...)\n")


def display_location_info(player_data, locations_data, npcs_data):
    clear_console()  # Clear the console before showing the new location info
    
    current_location = player_data['location_id']
    location = next(loc for loc in locations_data if loc['id'] == current_location)

    # Print the location name and description
    print("\n------------")
    print(f"{location['name'].upper()}")
    print("------------")
    print(location['description'], "\n")
    
    # Show available movement directions
    if 'directions' in location:
        for direction, connected_location in location['directions'].items():
            connected_location_name = next(loc for loc in locations_data if loc['id'] == connected_location)['name']
            print(f"Go {direction.capitalize()} to {connected_location_name}")

    # Show NPCs by title if not known, or by name if known
    if 'npcs' in location and location['npcs']:
        for npc_id in location['npcs']:
            npc = next(n for n in npcs_data if n['id'] == npc_id)
            if npc['id'] in player_data.get('known_npcs', []):
                print(f"Talk to {npc['name']}")
            else:
                print(f"Talk to {npc['title']}")

    # Show other options
    print("\nRestart")
    print("Save\n")
    print("Quit\n")


def main_game_loop():
    global player_data
    player_data = load_player()  # Reload player data each time the game starts
    
    while True:
        display_location_info(player_data, locations_data, npcs_data)
        
        command = input("What do you want to do? ").strip().lower()
        
        if command == "save":
            save_player(player_data)
        elif command == "quit":
            print("Thanks for playing!")
            break
        elif command == "restart":
            restart_game()  # Call the restart function to reset the game
            break  # Exit this loop so that the restart happens cleanly
        else:
            process_command(command, player_data, locations_data, npcs_data)


if __name__ == "__main__":
    main_game_loop()

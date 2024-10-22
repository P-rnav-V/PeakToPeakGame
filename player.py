import json

def load_player():
    """
    Loads the player's data from a JSON file.
    
    This function reads the player's current data, such as their inventory,
    location, and quest progress, from a predefined JSON file. The data structure
    is expected to contain key information about the player's state in the game.

    Returns:
        dict: A dictionary containing the player's data including inventory, 
              location, quests, and other relevant game states.
    """
    with open("json/player_data.json", encoding='utf-8') as f:
        return json.load(f)


def save_player(player_data):
    """
    Saves the player's data to a JSON file.
    
    This function writes the player's current data (such as their updated
    inventory, location, or quests) back to the JSON file, preserving their
    progress in the game.

    Args:
        player_data (dict): A dictionary containing the player's current state, 
                            including inventory, quests, and location.

    Behavior:
        - Overwrites the player's data in the JSON file with the updated state.
        - Prints a confirmation message after successfully saving the data.
    """
    with open("json/player_data.json", "w") as f:
        json.dump(player_data, f)
    print("Game saved successfully.")

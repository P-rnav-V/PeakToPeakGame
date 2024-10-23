import json
from map import load_map


# Load location data from the JSON file
def load_locations():
    """
    Loads location data from the specified JSON file.

    Returns:
        dict: A dictionary where each key is the location ID and the value is the location's details.
    """
    with open("json/mapSouth.json", encoding='utf-8') as f:
        return json.load(f)


# Handle player movement between locations
def move_player(direction, player_data, current_map_data):
    """
    Moves the player in the specified direction and handles inter-map travel if applicable.
    
    Args:
        direction (str): The direction the player wants to move.
        player_data (dict): The player's data, including their current location and map.
        current_map_data (dict): The data of the current map the player is in.
    """
    current_location = player_data['location_id']
    location = current_map_data[current_location]

    # Check if the direction is valid
    if direction in location['directions']:
        next_location = location['directions'][direction]

        # Check if the next location is on the same map
        if isinstance(next_location, str):
            # Move to the next location within the same map
            player_data['location_id'] = next_location
            print(f"You moved to: {current_map_data[next_location]['name']}")
        elif isinstance(next_location, dict):
            # Handle inter-map travel (transition to another map)
            new_map_file = next_location['file']  # The next map's file
            new_entry_point = next_location['entry_point']  # Entry point in the new map

            # Update player data with the new map and location
            player_data['current_map'] = new_map_file
            player_data['location_id'] = new_entry_point

            # Load the new map and update the player's location
            new_map_data = load_map(new_map_file)
            print(f"You have traveled to a new area: {new_map_data[new_entry_point]['name']}")
            return new_map_data  # Return the new map data
    else:
        print(f"You can't go {direction} from here.")
    
    return current_map_data  # Return the same map if no transition


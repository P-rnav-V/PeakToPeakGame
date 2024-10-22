import json

# Load location data from the JSON file
def load_locations():
    """
    Loads location data from the specified JSON file.
    
    The JSON file contains all the location details, such as
    location IDs, descriptions, and possible directions for player movement.
    
    Returns:
        list: A list of dictionaries, where each dictionary represents a location
              with its properties like 'id', 'name', 'description', and 'directions'.
    """
    with open("json/mapSouth.json", encoding='utf-8') as f:
        return json.load(f)


# Handle player movement between locations
def move_player(direction, player_data, locations_data):
    """
    Moves the player in the specified direction if a valid path exists.
    
    This function checks if the player's current location has a valid
    direction that corresponds to the command given. If the direction
    is valid, the player's location is updated; otherwise, an error message is shown.
    
    Args:
        direction (str): The direction in which the player wants to move (e.g., 'north', 'east').
        player_data (dict): The current state of the player, including their current location ID.
        locations_data (list): A list of location dictionaries that contain all available locations.
    
    Behavior:
        - If the direction is valid from the player's current location, the player's 'location_id' is updated.
        - If the direction is invalid, the player is informed that they can't go that way.
    """
    # Get the player's current location based on their location ID
    current_location = player_data['location_id']
    
    # Find the current location data from the locations list
    location = next(loc for loc in locations_data if loc['id'] == current_location)

    # Check if the requested direction is valid from the current location
    if direction in location['directions']:
        # Update the player's location ID to the new location based on the direction
        player_data['location_id'] = location['directions'][direction]
        print(f"You moved {direction} to {player_data['location_id']}.")
    else:
        # Inform the player that the direction is invalid
        print("You can't go that way!")

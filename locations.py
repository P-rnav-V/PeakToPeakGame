import json

# Load location data from the JSON file
def load_locations():
    with open("json/mapSouth.json", encoding='utf-8') as f:
        return json.load(f)

# Handle player movement between locations
def move_player(direction, player_data, locations_data):
    current_location = player_data['location_id']
    location = next(loc for loc in locations_data if loc['id'] == current_location)

    if direction in location['directions']:
        player_data['location_id'] = location['directions'][direction]
        print(f"You moved {direction} to {player_data['location_id']}.")
    else:
        print("You can't go that way!")

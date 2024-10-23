import json

def load_player():
    """Loads the player's data from a JSON file."""
    with open("json/player_data.json", encoding='utf-8') as f:
        return json.load(f)

def save_player(player_data):
    """Saves the player's data to a JSON file."""
    with open("json/player_data.json", "w", encoding='utf-8') as f:
        json.dump(player_data, f, indent=4)
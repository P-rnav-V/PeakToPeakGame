import json

# Load player data from a JSON file
def load_player():
    with open("json/player_data.json", encoding='utf-8') as f:
        return json.load(f)

# Save player data back to the JSON file
def save_player(player_data):
    with open("json/player_data.json", "w") as f:
        json.dump(player_data, f)
    print("Game saved successfully.")

# Example: show player inventory
def show_inventory(player_data):
    print("Your inventory:")
    for item in player_data['inventory']:
        print(f"- {item['item_id']} (Quantity: {item['quantity']})")

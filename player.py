import json


class Player:
    """
    The Player class stores and manages the player's data including
    current location, inventory, and stats
    """

    def __init__(self, player_file):
        """
        Initialise the Player object by loading data from a JSON file

        @param player_file: str - Path to the JSON file containing player data
        """
        self.data = self.load_player_data(player_file)
        self.location = self.data['location_id']
        self.inventory = self.data['inventory']
        self.weapon = self.data['equipment'].get('weapon')
        self.armour = self.data['equipment'].get('armour')

    def load_player_data(self, player_file):
        """
        Loads the player data from a JSON file.

        @param player_file: str - Path to the JSON file containing player data

        @return: dict - Dictionary containing player data
        """
        with open(player_file) as f:
            return json.load(f)

    def update_location(self, new_location_id):
        """
        Updates the player location based on the new location ID.

        @param new_location_id: str - New location ID that player will be updated to
        """
        self.location = new_location_id

    def pickup_item(self, item):
        self.inventory.append(item)

    def equip_item(self, item_name):
        for item in self.inventory:
            if item.name.lower() == item_name.lower():
                if item.type == "weapon":
                    self.weapon = item
                    self.data['equipment']['weapon'] = item_name
                    print(f"You equipped {item.name} as your weapon!")
                    self.inventory.remove(item)
                    return
                elif item.type == "armour":
                    self.armour = item  # Equip the armor
                    self.data['equipment']['armour'] = item.name  # Update the JSON data
                    print(f"You equipped {item.name} as your armour!")
                    self.inventory.remove(item)
                    return

        print(f"No item named '{item_name}' in your inventory!")

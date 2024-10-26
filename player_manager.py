import json

class Player:
    def __init__(self, player_data, player_data_path):
        self.id = player_data.get('id')
        self.name = player_data.get('name')
        self.level = player_data.get('level', 1)
        self.experience = player_data.get('experience', 0)
        self.gold = player_data.get('gold', 0)
        self.stats = player_data.get('stats', {})
        self.inventory = player_data.get('inventory', [])
        self.equipment = player_data.get('equipment', {})
        self.location_id = player_data.get('location_id', 'village_entrance')
        self.current_map = player_data.get('current_map', 'assets/maps/mapSouth.json')
        self.quests = player_data.get('quests', {
            'active_quests': [],
            'completed_quests': []
        })
        self.player_data_path = player_data_path
        self.quest_manager = None

    # Methods for managing quests
    def add_quest(self, quest_id):
        if quest_id not in self.quests['active_quests']:
            self.quests['active_quests'].append(quest_id)
            print(f"Quest {quest_id} added to active quests.")

    def complete_quest(self, quest_id):
        if quest_id in self.quests['active_quests']:
            self.quests['active_quests'].remove(quest_id)
            self.quests['completed_quests'].append(quest_id)
            print(f"Quest {quest_id} completed.")

    # Methods for inventory management
    def add_item_to_inventory(self, item):
        """Adds an item to the player's inventory."""
        self.inventory.append(item)
        print(f"{item} added to inventory.")

        # Loop through active quests to check if the item fulfills any fetch quest
        for quest_id in self.quests['active_quests']:
            quest = self.quest_manager.quests.get(quest_id)  # Use quest_manager linked in main.py
            if quest:
                # Find fetch-type objectives and check if quest is completed
                for objective in quest.get('objectives', []):
                    if objective['type'] == 'fetch':
                        self.quest_manager.check_fetch_quest_completion(quest, objective, quest_id)

    def remove_item(self, item):
        if item in self.inventory:
            self.inventory.remove(item)
            print(f"{item} removed from inventory.")

    def check_inventory(self):
        if self.inventory:
            print("Your inventory contains:")
            for item in self.inventory:
                print(f"- {item}")
        else:
            print("Your inventory is empty.")

    def move_to(self, new_location_id, new_map_file=None):
        self.location_id = new_location_id
        if new_map_file:
            self.current_map = new_map_file  # Update current map if provided
        self.save()

    # Method to export player data for saving
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'level': self.level,
            'experience': self.experience,
            'gold': self.gold,
            'stats': self.stats,
            'inventory': self.inventory,
            'equipment': self.equipment,
            'location_id': self.location_id,
            'current_map': self.current_map,
            'quests': self.quests
        }

    def save(self):
        """Save the player's data to the file."""
        try:
            with open(self.player_data_path, 'w') as file:
                json.dump(self.to_dict(), file, indent=4)
                print("Player data saved successfully.")
        except Exception as e:
            print(f"Failed to save player data: {e}")

    def has_items(self, required_items):
        return all(item in self.inventory for item in required_items)

    def has_condition_to_unhide(self):
        return 'note' in self.inventory


def load_player_data(player_data_path):
    """Load player data from a JSON file and create a Player object."""
    try:
        with open(player_data_path, 'r') as file:
            player_data = json.load(file)
            print("Trying to load player_data")
            return Player(player_data, player_data_path)
    except FileNotFoundError:
        print(f"Player data file not found at {player_data_path}")
        return None


def save_player_data(player_data_path, player):
    """Save player data to a JSON file."""
    try:
        with open(player_data_path, 'w') as file:
            json.dump(player.to_dict(), file, indent=4)
            print("Player data saved successfully.")
    except Exception as e:
        print(f"Failed to save player data: {e}")

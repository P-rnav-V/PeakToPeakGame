import json
import sys

from quest_manager import QuestManager


class Player:
    def __init__(self, player_data_path='assets/player_data.json'):
        self.load(player_data_path)
        self.player_data_path = player_data_path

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
        player_data = {
            "id": self.id,
            "name": self.name,
            "level": self.level,
            "experience": self.experience,
            "gold": self.gold,
            "stats": self.stats,
            "inventory": self.inventory,
            "equipment": self.equipment,
            "location_id": self.location_id,
            "current_map": self.current_map,
            "quests": {
                "active_quests": [],
                "completed_quests": self.quests['completed_quests']
            }
        }

        # Save quest progress
        for quest_id in self.quests['active_quests']:
            quest = self.quest_manager.get_quest_by_id(quest_id)
            quest_data = {
                "id": quest_id,
                "name": quest["name"],
                "objectives": quest["objectives"],  # Saving objectives and progress
                "status": quest["status"]
            }
            player_data['quests']['active_quests'].append(quest_data)
            print(f"Saving progress for quest '{quest_id}': {quest['objectives']}")

        try:
            with open(self.player_data_path, 'w') as file:
                json.dump(player_data, file, indent=4)  # Save player_data here
                print("Player data saved successfully.")
        except Exception as e:
            print(f"Failed to save player data: {e}")

    def load(self, player_data_path):
        with open(player_data_path, 'r') as file:
            player_data = json.load(file)

        self.id = player_data['id']
        self.name = player_data['name']
        self.level = player_data['level']
        self.experience = player_data['experience']
        self.gold = player_data['gold']
        self.stats = player_data['stats']
        self.inventory = player_data['inventory']
        self.equipment = player_data['equipment']
        self.location_id = player_data['location_id']
        self.current_map = player_data['current_map']

        # Load quest data
        self.quests = {
            "active_quests": [],
            "completed_quests": player_data['quests']['completed_quests']
        }

        self.quest_manager = QuestManager()

        # Restore active quests and progress
        for saved_quest in player_data['quests']['active_quests']:
            quest_id = saved_quest['id']
            quest = self.quest_manager.get_quest_by_id(quest_id)

            # Restore quest objectives and progress from the saved data
            quest['objectives'] = saved_quest['objectives']  # Restore objectives with progress
            quest['status'] = saved_quest['status']
            self.quests['active_quests'].append(quest_id)
            print(f"Restoring progress for quest '{quest_id}': {quest['objectives']}")

        print("Player data loaded successfully.")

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

        for quest_id in self.quests['active_quests']:
            quest = self.quest_manager.get_quest_by_id(quest_id)

            for objective in quest['objectives']:
                if objective['type'] == 'fetch' and item in objective['items']:
                    objective['progress'] += 1
                    print(
                        f"Progress for quest '{quest['name']}': {objective['progress']}/{objective['amount']} {item} collected.")
                    # Save player progress after quest is updated
                    self.save()

                    # Check if the quest is ready to be completed
                    if objective['progress'] >= objective['amount']:
                        print(f"Quest '{quest['name']}' is ready to be handed in.")
                    return  # Exit after updating the first relevant quest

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

    def has_items(self, required_items):
        return all(item in self.inventory for item in required_items)

    def has_condition_to_unhide(self, items):
        if isinstance(items, str):
            return items in self.inventory
        elif isinstance(items, list):
            return all(item in self.inventory for item in items)
        return False

    def display_quest_log(self):
        print("\n=== Quest Log ===")

        # Display active quests
        if self.quests['active_quests']:
            print("\nActive Quests:")
            for quest_id in self.quests['active_quests']:
                quest = self.quest_manager.get_quest_by_id(quest_id)
                print(f"- {quest['name']}: {quest['description']}")
                # Show objective progress
                for objective in quest['objectives']:
                    if objective['type'] == 'kill':
                        print(
                            f"  Objective: Kill {objective['amount']} {objective['target']} (Progress: {objective['progress']}/{objective['amount']})")
                    elif objective['type'] == 'fetch':
                        print(
                            f"  Objective: Collect {objective['amount']} {', '.join(objective['items'])} (Progress: {objective['progress']}/{objective['amount']})")
        else:
            print("No active quests.")

        # Display completed quests
        if self.quests['completed_quests']:
            print("\nCompleted Quests:")
            for quest_id in self.quests['completed_quests']:
                quest = self.quest_manager.get_quest_by_id(quest_id)
                print(f"- {quest['name']}: Completed")
        else:
            print("No completed quests.")

    def take_damage(self, damage):
        self.stats['health'] -= damage
        print(f"Player took {damage} damage from the mist. Current health: {self.stats['health']}")

        if self.stats['health'] <= 0:
            self.handle_death()

    def handle_death(self):
        """Handle player's death."""
        print("You have succumbed to the mist...")
        sys.exit()

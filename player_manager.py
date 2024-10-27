import json
import sys


class Player:
    def __init__(self, player_data_path='assets/player_data.json'):
        self.id = "player"
        self.name = "Oskar"
        self.level = 1
        self.experience = 0
        self.gold = 50
        self.stats = {
            "health": 100,
            "mana": 50,
            "strength": 10
        }
        self.inventory = []
        self.equipment = {}
        self.location_id = "village_entrance"
        self.current_map = "assets/maps/mapSouth.json"

        # Initialize quests as an empty dictionary before loading player data
        self.quests = {
            "active_quests": [],
            "completed_quests": []
        }

        self.player_data_path = player_data_path
        self.load(player_data_path)  # Load player data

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
                "active_quests": [self.format_quest_for_save(q) for q in self.quests['active_quests']],
                "completed_quests": self.quests['completed_quests']
            }
        }

        with open(self.player_data_path, 'w') as file:
            json.dump(player_data, file, indent=4)
        print("Player data saved successfully.")

    def load(self, player_data_path):
        """Loads the player's data from a JSON file."""
        try:
            with open(player_data_path, 'r') as file:
                data = json.load(file)

            # Load the basic player data
            self.id = data.get('id', self.id)
            self.name = data.get('name', self.name)
            self.level = data.get('level', self.level)
            self.experience = data.get('experience', self.experience)
            self.gold = data.get('gold', self.gold)
            self.stats = data.get('stats', self.stats)
            self.inventory = data.get('inventory', [])
            self.equipment = data.get('equipment', {})
            self.location_id = data.get('location_id', self.location_id)
            self.current_map = data.get('current_map', self.current_map)

            # Ensure quests are not duplicated when loaded
            self.quests = {
                "active_quests": data.get('quests', {}).get('active_quests', []),
                "completed_quests": data.get('quests', {}).get('completed_quests', [])
            }

            print("Player data loaded successfully.")
        except (FileNotFoundError, json.JSONDecodeError):
            print(f"Error loading player data from {player_data_path}. Initializing with default values.")

    def format_quest_for_save(self, quest):
        """Prepare quest data for saving, ensuring the quest id is included."""
        return {
            "id": quest.get("id"),  # Ensure the quest id is saved
            "name": quest["name"],
            "description": quest["description"],
            "giver_npc": quest.get("giver_npc", ""),
            "objectives": quest["objectives"],
            "status": quest["status"]
        }

    # Methods for managing quests
    def add_quest(self, quest_id):
        if quest_id not in self.quests['active_quests']:
            self.quests['active_quests'].append(quest_id)
            print(f"Quest {quest_id} added to active quests.")

    def get_quest_status(self, quest_id):
        """Returns the quest status (inactive, active, complete) for the given quest ID."""
        for quest in self.quests['active_quests']:
            if quest['id'] == quest_id:
                # Check if the quest is fully completed but not handed in yet
                if all(obj['progress'] >= obj['amount'] for obj in quest['objectives']):
                    return 'complete'
                return 'active'
        for quest in self.quests['completed_quests']:
            if quest['id'] == quest_id:
                return 'handed_in'  # Optional state if you want to distinguish between completed and handed in quests
        return 'inactive'  # Quest not started yet

    # Methods for inventory management
    def add_item_to_inventory(self, item):
        """Adds an item to the player's inventory."""
        self.inventory.append(item)
        print(f"{item} added to inventory.")

        # Loop through active quests to check for fetch objectives
        for quest in self.quests['active_quests']:
            if quest is None:
                print("Warning: Encountered None quest in active quests.")
                continue  # Skip if the quest is None

            for objective in quest.get('objectives', []):
                if objective['type'] == 'fetch' and item in objective['items']:
                    objective['progress'] += 1
                    print(
                        f"Progress for quest '{quest['name']}': {objective['progress']}/{objective['amount']} items collected.")

                    # Check if the objective is complete
                    if objective['progress'] >= objective['amount']:
                        print(f"Objective for '{quest['name']}' completed!")
                        # You can add additional logic here to mark the quest as completed

        # After updating quest progress, save the player data
        self.save()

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

    def display_quest_log(self, npc_list):
        print("\n=== Quest Log ===")

        # Display active quests
        if self.quests['active_quests']:
            print("\nActive Quests:")
            for quest in self.quests['active_quests']:
                # Ensure we print the quest only once
                print(f"- {quest['name']}: {quest['description']}")
                for objective in quest['objectives']:
                    obj_type = objective['type']
                    if obj_type == 'fetch':
                        print(
                            f"  Objective: Collect {objective['amount']} {', '.join(objective['items'])} (Progress: {objective['progress']}/{objective['amount']})")
                    elif obj_type == 'kill':
                        print(
                            f"  Objective: Kill {objective['amount']} {objective['target']} (Progress: {objective['progress']}/{objective['amount']})")
                    elif obj_type == 'talk':
                        npc_name = npc_list.get(objective['target'], objective['target'])
                        status = objective['amount'] == objective['progress']
                        if status:
                            status = "Complete"
                        else:
                            status = "Incomplete"
                        print(
                            f" Objective: Talk to {npc_name}: {status}"
                        )
        else:
            print("No active quests.")

            # Display completed quests
        if self.quests['completed_quests']:
            print("\nCompleted Quests:")
            for quest in self.quests['completed_quests']:
                print(f"- {quest['name']}: {quest['description']}")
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

    def has_active_quest(self, quest_id, quest_manager):
        """Check if the player has a given quest in their active quests."""
        return any(quest['id'] == quest_id for quest in self.quests['active_quests'])

    def activate_quest(self, quest_id, quest_manager):
        """Activate a quest and add it to the player's active quests using the QuestManager."""
        # Retrieve the quest from the quest manager
        quest = quest_manager.get_quest_by_id(quest_id)

        if quest is None:
            print(f"Quest with ID {quest_id} not found in QuestManager.")
            return  # Exit early if the quest doesn't exist

        # Ensure the quest has an 'id' field
        quest['id'] = quest_id  # Explicitly set the quest ID

        # Add the quest to active quests
        quest['status'] = 'active'
        self.quests['active_quests'].append(quest)
        self.save()  # Save the player state
        print(f"Quest '{quest['name']}' activated for the player.")

    def check_quest_completion(self, quest_id):
        """Check if the player has completed the objectives for a given quest."""
        for quest in self.quests['active_quests']:
            if quest['id'] == quest_id:
                # Check if all objectives are completed
                return all(obj['progress'] >= obj['amount'] for obj in quest['objectives'])
        return False

    def get_quest_by_id(self, quest_id, quest_manager):
        """Retrieve a quest by its ID from the global quest pool (or quest manager)."""
        quest = quest_manager.get_quest_by_id(quest_id)

        if quest:
            return quest
        else:
            print(f"Quest with ID {quest_id} not found.")
            return None

    def complete_quest(self, quest_id):
        """Mark a quest as complete and move it to completed quests."""
        for quest in self.quests['active_quests']:
            if quest['id'] == quest_id:
                quest['status'] = 'complete'
                self.quests['completed_quests'].append(quest)
                self.quests['active_quests'].remove(quest)
                self.save()  # Save the player state
                break

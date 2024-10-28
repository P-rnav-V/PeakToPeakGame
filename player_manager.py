import json
import sys
from inventory_manager import InventoryManager
from item_manager import Item, EquippableItem, HealingPotion, item_definitions


class Player:
    def __init__(self, item_definitions, player_data_path='assets/player_data.json'):
        self.id = "player"
        self.name = "Oskar"
        self.level = 1
        self.experience = 0
        self.gold = 50
        self.stats = {
            "health": 100,
            "attack": 10,
            "defense": 10
        }
        self.inventory = []
        self.equipment = {
            'weapon': None,
            'armor': None
        }
        self.location_id = "village_entrance"
        self.current_map = "assets/maps/mapSouth.json"

        # Initialize quests as an empty dictionary before loading player data
        self.quests = {
            "active_quests": [],
            "completed_quests": []
        }

        self.player_data_path = player_data_path
        self.inventory_manager = InventoryManager(self, item_definitions)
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

            # Convert the inventory to a list of dictionaries
            "inventory": [item.to_dict() for item in self.inventory],

            # Save the equipment (weapon and armor), ensuring they are serialized correctly
            "equipment": {
                "weapon": self.equipment['weapon'].to_dict() if self.equipment['weapon'] else None,
                "armor": self.equipment['armor'].to_dict() if self.equipment['armor'] else None
            },

            # Save the player's location and map
            "location_id": self.location_id,
            "current_map": self.current_map,

            # Save the player's quests
            "quests": {
                "active_quests": self.quests.get("active_quests", []),
                "completed_quests": self.quests.get("completed_quests", [])
            }
        }

        with open(self.player_data_path, 'w') as file:
            json.dump(player_data, file, indent=4)
        # print("Player data saved successfully.")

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
            self.inventory = [self.item_from_dict(item_data) for item_data in data.get("inventory", [])]
            equipment_data = data.get('equipment', {})
            self.equipment = {
                'weapon': self.item_from_dict(equipment_data.get('weapon')) if equipment_data.get('weapon') else None,
                'armor': self.item_from_dict(equipment_data.get('armor')) if equipment_data.get('armor') else None
            }
            self.location_id = data.get('location_id', self.location_id)
            self.current_map = data.get('current_map', self.current_map)

            # Ensure quests are not duplicated when loaded
            self.quests = {
                "active_quests": data.get('quests', {}).get('active_quests', []),
                "completed_quests": data.get('quests', {}).get('completed_quests', [])
            }

            self.inventory_manager = InventoryManager(self, item_definitions)

            print("Player data loaded successfully.")
        except (FileNotFoundError, json.JSONDecodeError):
            print(f"Error loading player data from {player_data_path}. Initializing with default values.")

    def item_from_dict(self, item_data):
        """Recreates an item (Item or EquippableItem) from a dictionary."""
        item_type = item_data["item_type"]
        if item_type == "weapon" or item_type == "armor":
            return EquippableItem.from_dict(item_data)
        else:
            return Item.from_dict(item_data)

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

    def pick_item_up(self, item, current_room):
        self.inventory_manager.add_item(item, current_room)

    def remove_item(self, item):
        self.inventory_manager.remove_item(item)

    def check_inventory(self):
        self.inventory_manager.check_inventory()

    def has_items(self, required_items):
        return self.inventory_manager.has_items(required_items)

    def has_condition_to_unhide(self, required_items):
        return self.inventory_manager.has_conditions_to_unhide(required_items)

    def move_to(self, new_location_id, new_map_file=None):
        self.location_id = new_location_id
        if new_map_file:
            self.current_map = new_map_file  # Update current map if provided
        self.save()

    def equip_item(self, item):
        """Equip an item if it's in the inventory and update the player's stats."""
        if item in self.inventory:
            # print(f"Item found in inventory: {item.name}, type: {type(item)}")
            if isinstance(item, EquippableItem):
                if item.item_type == 'armor':
                    self.equip_armor(item)
                elif item.item_type == 'weapon':
                    self.equip_weapon(item)
            else:
                print(f"{item.name} is not equippable.")
        else:
            print(f"{item.name} is not in the inventory.")

    def unequip_item(self, item_type):
        """Unequip an item of the given type (armor or weapon)."""
        if item_type == 'armor':
            self.unequip_armor()
        elif item_type == 'weapon':
            self.unequip_weapon()

    def equip_armor(self, armor):
        """Equip armor and update the player's defense stats."""
        if armor in self.inventory:
            self.inventory.remove(armor)
        self.equipment['armor'] = armor
        self.stats['defense'] += armor.stats.get('defense', 0)
        print(f"Equipped {armor.name}. Defense is now {self.stats['defense']}.")

    def unequip_armor(self):
        """Unequip current armor and adjust defense stats."""
        current_armor = self.equipment['armor']
        if current_armor:
            self.stats['defense'] -= current_armor.stats.get('defense', 0)
            self.equipment['armor'] = None
            print(f"Unequipped {current_armor.name}. Defense is now {self.stats['defense']}.")

    def equip_weapon(self, weapon):
        """Equip weapon and update the player's attack stats."""
        if weapon in self.inventory:
            self.inventory.remove(weapon)

        # Equip the new weapon
        self.equipment['weapon'] = weapon
        self.stats['attack'] += weapon.stats.get('attack', 0)
        print(f"Equipped {weapon.name}. Attack is now {self.stats['attack']}.")

        self.save()

    def unequip_weapon(self):
        """Unequip the current weapon and adjust attack stats."""
        current_weapon = self.equipment['weapon']
        if current_weapon:
            # Reduce the player's attack by the weapon's attack stat
            self.stats['attack'] -= current_weapon.stats.get('attack', 0)

            # Add the weapon back to the inventory
            self.inventory.append(current_weapon)

            # Remove the weapon from the equipment slot
            self.equipment['weapon'] = None
            print(f"Unequipped {current_weapon.name}. Attack is now {self.stats['attack']}.")

            self.save()

    def check_equipment(self):
        """Display the player's currently equipped weapon and armor."""
        weapon = self.equipment.get('weapon', None)
        armor = self.equipment.get('armor', None)

        print("\n=== Current Equipment ===")

        # Check and display the equipped weapon
        if weapon:
            # Extract the 'attack' value from the dictionary if present
            weapon_stat = weapon.stats.get('attack', 0)
            print(f"Weapon: {weapon.name} (Attack: {weapon_stat})")
        else:
            print("Weapon: None equipped")

        # Check and display the equipped armor
        if armor:
            # Extract the 'defense' value from the dictionary if present
            armor_stat = armor.stats.get('defense', 0)
            print(f"Armor: {armor.name} (Defense: {armor_stat})")
        else:
            print("Armor: None equipped")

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

    def use_healing_potion(self, potion_name):
        """Uses a healing potion from the inventory and restores health."""
        potion = next((item for item in self.inventory if
                       isinstance(item, HealingPotion) and item.name.lower() == potion_name.lower()), None)

        if potion:
            self.inventory.remove(potion)
            self.stats['health'] += potion.healing_amount
            max_health = 100  # Assuming max health is 100, adjust this as necessary
            if self.stats['health'] > max_health:
                self.stats['health'] = max_health
            print(
                f"Used {potion.name}, restored {potion.healing_amount} health. Current health: {self.stats['health']}.")
            self.save()
        else:
            print(f"No {potion_name} found in inventory.")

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

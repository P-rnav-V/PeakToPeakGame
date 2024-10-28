import json

from item_manager import item_definitions


class MapManager:
    def __init__(self, map_file):
        self.map_data = self.load_map(map_file)
        self.current_map_file = map_file

    def load_map(self, map_file):
        try:
            with open(map_file, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            print(f"Error: The map file '{map_file}' could not be found.")
            return None  # Return None or handle this gracefully to prevent crashes
        except Exception as e:
            print(f"Error: Failed to load the map file '{map_file}': {e}")
            return None

    def describe_location(self, player, npc_list):
        location = self.map_data.get(player.location_id, {})
        if not location:
            print("You are in an unknown location.")
            return

        # Check for enemies in the room
        if 'enemies' in location and location['enemies']:
            enemy_id = location['enemies'][0]  # Take the first enemy for now
            # print(f"Enemy {enemy_id} is in the room.")
            return enemy_id  # Return the enemy ID to use in combat

        # Print a formatted header for the room
        print(f"\n=== {location['name'].upper()} ===")
        print(location['description'])

        # Display available exits
        if location['directions']:
            print("\nYou can go:")
            for direction, next_location_id in location['directions'].items():
                if isinstance(next_location_id, dict):
                    # Exits to another map
                    print(f"{direction.capitalize()} --- {next_location_id['name']}")
                else:
                    next_location = self.map_data.get(next_location_id)
                    if next_location:
                        if next_location and next_location.get("hidden") and "required_items" in next_location:
                            # Check if the player has the required item to reveal the hidden room
                            if any(item in player.inventory for item in next_location['required_items']):
                                print(f"{direction.capitalize()} --- {next_location['name']}")
                        elif not next_location.get("hidden"):  # Display normal exits
                            print(f"{direction.capitalize()} --- {next_location['name']}")
                    else:
                        print(f"Warning: No location data found for {next_location_id}")

        npc_ids = location.get('npcs', [])

        # Display NPCs in the room
        npc_names = self.get_npc_names(location.get('npcs'), npc_list)
        if npc_names:
            print("\nNPCs here:")
            for npc in npc_names:
                print(f"  - {npc}")
        else:
            print("\nThere are no NPCs here.")

        # Display items in the room
        if location.get('items'):
            print("\nItems here:")
            for item_id in location['items']:
                item = item_definitions.get(item_id)  # Get the actual item object from item_definitions
                if item:
                    print(f"  - {item.name}")  # Print the item's name
                else:
                    print(f"  - Unknown item: {item_id}")  # Handle case where the item ID doesn't exist
        else:
            print("\nThere are no items here.")

        if location.get('is_mist_zone', False):
            print()
            self.display_mist_warning(player)

        print()  # Add spacing after the description

    def get_npc_names(self, npc_ids, npc_list):
        return [npc.name for npc in npc_list if npc.id in npc_ids]

    def move_player(self, player, direction, npc_list):
        """Move the player in a specified direction and handle inter-map transitions."""
        current_location = self.map_data.get(player.location_id)
        directions = current_location.get('directions', {})

        if direction in directions:
            next_location_info = directions[direction]

            # Handle inter-map transitions (dict)
            if isinstance(next_location_info, dict):
                new_map_file = next_location_info.get('file')
                entry_point = next_location_info.get('entry_point')

                if not new_map_file or not entry_point:
                    print("Error: Missing file or entry point for map transition.")
                    return None

                # Load the new map and update the player's location
                new_map_data = self.load_map(new_map_file)
                if new_map_data:
                    self.map_data = new_map_data  # Switch to the new map's data
                    player.move_to(entry_point, new_map_file)
                    self.current_map_file = new_map_file
                    print(f"\nYou have entered {next_location_info['name']}.")
                    next_location = self.map_data.get(entry_point)
                    if not next_location:
                        print(f"Error: No location data found for entry point '{entry_point}' in the new map.")
                        return None
                    self.describe_location(player, npc_list)
                    return next_location
                else:
                    print("Error: Failed to load the new map.")
                    return None

            # Handle normal movement within the same map (string)
            elif isinstance(next_location_info, str):
                next_location = self.map_data.get(next_location_info)

                if not next_location:
                    print(f"Error: No location data found for {next_location_info}.")
                    return None  # Return None if the next location does not exist

                # Check if the location is hidden
                if next_location.get('hidden', False):
                    required_items = next_location.get('required_items', [])
                    if not player.has_items(required_items):
                        print(f"Cannot go {direction}. You need {', '.join(required_items)} to enter.")
                        return None  # Player lacks required items, block the movement

                # Check if it's a mist zone and apply mist damage
                if next_location.get('is_mist_zone', False):
                    mist_damage = 5
                    player.take_damage(mist_damage)

                # Update the player's location
                player.location_id = next_location_info
                # print(f"\nMoved to {next_location['name']}.")
                self.describe_location(player, npc_list)
                return next_location

            else:
                print("Error: Invalid direction or unsupported map transition format.")
                return None

        else:
            print(f"Cannot go {direction} from here.")
            return None

    def display_mist_warning(self, player):
        """Display a warning when the player is in a mist zone."""
        if player.stats['health'] > 50:
            print("🟡  Warning: The mist is draining your strength. Be cautious!")
        elif player.stats['health'] > 20:
            print("🔴  Urgent: The mist feels heavier... your body weakens!")
        else:
            print("💀  Critical: The mist is overwhelming! You must leave soon!")

    def get_current_location(self, location_id):
        location = self.map_data.get(location_id)

        if location:
            location['items'] = [item_definitions[item] for item in location['items'] if item in item_definitions]
            return location
        else:
            print(f"Error: No location data found for {location_id}")
            return None

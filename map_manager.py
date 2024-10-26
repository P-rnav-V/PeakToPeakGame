import json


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
        """Print the description of the player's current location, possible directions, and NPCs."""
        location = self.map_data[player.location_id]

        # Print location name and description
        print(f"\n=== {location['name']} ===")
        print(f"{location['description']}\n")

        # Display available directions (check for hidden rooms and item requirements)
        directions = location.get('directions', {})
        available_directions = []
        for direction, next_location_info in directions.items():
            # Handle directions leading to another map (dict)
            if isinstance(next_location_info, dict):
                next_location_name = next_location_info.get('name')
                available_directions.append(f"{direction.capitalize()} (to {next_location_name})")
            # Handle directions within the same map (string)
            elif isinstance(next_location_info, str):
                next_location = self.map_data[next_location_info]

                # Check if the room is hidden
                if next_location.get('hidden', False):
                    if not player.has_condition_to_unhide():  # Define your condition check here
                        continue  # Skip showing this direction

                # Check if the room has required items
                required_items = next_location.get('required_items', [])
                if required_items and not player.has_items(required_items):
                    print(f"You need {', '.join(required_items)} to go {direction}.")
                else:
                    available_directions.append(direction.capitalize())
            else:
                print(f"Error: Invalid room ID in direction '{direction}'.")

        if available_directions:
            print(f"You can go: {', '.join(available_directions)}")
        else:
            print("There are no obvious exits here.")

    def get_npc_names(self, npc_ids, npc_list):
        return [npc.name for id, npc in npc_list.items() if id in npc_ids]

    def move_player(self, player, direction, npc_list):
        """Move the player in a specified direction and handle inter-map transitions."""
        current_location = self.map_data[player.location_id]
        directions = current_location.get('directions', {})

        if direction in directions:
            next_location_info = directions[direction]

            # Handle inter-map transitions (dict)
            if isinstance(next_location_info, dict):
                new_map_file = next_location_info['file']
                entry_point = next_location_info['entry_point']

                # Load the new map and update the player's location
                new_map_data = self.load_map(new_map_file)
                if new_map_data:
                    self.map_data = new_map_data
                    player.move_to(entry_point, new_map_file)
                    self.current_map_file = new_map_file
                    print(f"\nYou have entered {next_location_info['name']}.")
                    self.describe_location(player, npc_list)
                else:
                    print("Error: Failed to load the new map.")

            # Handle normal movement within the same map (string)
            elif isinstance(next_location_info, str):
                next_location = self.map_data[next_location_info]

                if next_location.get('hidden', False):
                    if not player.has_condition_to_unhide():
                        print(f"Cannot go {direction} from here.")
                        return  # Block movement to the hidden room
                # Check if there are item requirements
                required_items = next_location.get('required_items', [])
                if required_items and not player.has_items(required_items):
                    print(f"You need {', '.join(required_items)} to enter {next_location['name']}.")
                else:
                    player.move_to(next_location_info)
                    self.describe_location(player, npc_list)

        else:
            print(f"Cannot go {direction} from here.")

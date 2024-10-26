import json


class MapManager:
    def __init__(self, map_file):
        self.map_data = self.load_map(map_file)

    def load_map(self, map_file):
        with open(map_file, 'r') as file:
            return json.load(file)

    def describe_location(self, player, npc_list):
        location = self.map_data[player.location_id]
        print(f"\n=== {location['name']} ===")
        print(f"{location['description']}\n")

        directions = location.get('directions', {})
        if directions:
            available_directions = ", ".join([direction.capitalize() for direction in directions.keys()])
            print(f"You can go: {available_directions}\n")
        else:
            print("There are no obvious exits here, how'd you get here?")

        if location.get('npcs'):
            npc_names = self.get_npc_names(location['npcs'], npc_list)
            print(f"NPCs here: {', '.join(npc_names)}")
        else:
            print("There are no NPCs here.")

        if location.get('items'):
            print(f"Items available: {', '.join(location['items'])}")
        else:
            print("There are no items here.")

    def get_npc_names(self, npc_ids, npc_list):
        return [npc.name for id, npc in npc_list.items() if id in npc_ids]

    def move_player(self, player, direction, npc_list):
        """Move the player in a specified direction."""
        current_location = self.map_data[player.location_id]
        if direction in current_location['directions']:
            new_location_id = current_location['directions'][direction]
            player.move_to(new_location_id)
            self.describe_location(player, npc_list)
        else:
            print(f"Cannot go {direction} from here.")

# import json
#
# from inventory import loaded_items
# from npc import NPC
#
# npc_manager = NPC('assets/npcs.json')
#
# class Map:
#     """
#     The Map class handles the loading of map data and manages the player's
#     movement within the game world.
#     """
#
#     def __init__(self, map_file):
#         """
#        Initialise the Map object by loading the map data from a JSON file.
#
#        @param map_file: str - Path to the JSON file containing map data
#        """
#         self.map_data = None
#         self.load_map(map_file)
#
#     def load_map(self, map_file):
#         """
#         Loads the map data from a JSON file.
#
#         @param map_file: str - Path to the JSON file containing map data
#
#         @return: dict - Dictionary containing map data
#         """
#         with open(map_file) as f:
#             self.map_data = json.load(f)
#
#
#     def display_current_location(self, current_location_id):
#         """
#         Displays the current location details, including name, description,
#         and available directions.
#
#         @param current_location_id: str - The player's current location ID
#         """
#         current_location = self.map_data[current_location_id]
#
#         print('-' * len(current_location["name"]))
#         print(current_location["name"].upper())
#         print('-' * len(current_location["name"]))
#         print(f"{current_location["description"]}\n")
#
#         for direction, destination_id in current_location["directions"].items():
#             if isinstance(destination_id, dict):
#                 destination_name = destination_id['name']
#             else:
#                 destination_name = self.map_data[destination_id]["name"]
#
#             print(f"{direction.capitalize()}: {destination_name}")
#
#         if 'npcs' in current_location and current_location['npcs']:
#             print("\nNPCs in this location:")
#             for npc in current_location['npcs']:
#                 print(npc_manager.data[npc]['name'])
#
#         if 'items' in current_location and current_location['items']:
#             print("\nItems in this location:")
#             for item in current_location['items']:
#                 item = loaded_items[item]
#                 print(f"{item.name} - {item.description}")
#
#
#     def is_valid_direction(self, current_location_id, direction):
#         """
#         Checks if the given direction is valid from the player's current location.
#
#         @param current_location_id: str - The player's current location ID
#         @param direction: str - The direction the player wants to move (e.g., "north", "south")
#
#         @return: bool - True if the direction is valid, False otherwise
#         """
#         if direction in self.map_data[current_location_id]["directions"]:
#             return True
#         else:
#             return False
#
#     def is_map_exit(self, current_location_id, direction):
#         return isinstance(self.map_data[current_location_id]["directions"][direction], dict)
#
#     def get_new_location(self, current_location_id, direction):
#         """
#         Retrieves the new location ID based on the direction the player chooses.
#
#         @param current_location_id: str - The player's current location ID
#         @param direction: str - The direction the player wants to move (e.g., "north", "south")
#
#         @return: str - The ID of the new location
#         """
#         new_location_id = self.map_data[current_location_id]["directions"][direction]
#         return new_location_id
#
#     def get_new_map(self, current_location_id, direction):
#         new_map = self.map_data[current_location_id]["directions"][direction]
#         return [new_map["file"], new_map["entry_point"]]
#

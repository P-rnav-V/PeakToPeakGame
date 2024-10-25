import json


class NPC:

    def __init__(self, file):
        with open(file) as f:
            self.data = json.load(f)

    def get_npc_in_location(self, player_location):
        """
        Iterates over the NPC object which houses all the npcs, and returns the ID of the one that matches location with the player's location

        Returns:
            A string containing the ID of the matching NPC:
        """
        for key, value in self.data.items():
            if player_location in value['location_id']:
                return key

    def get_npc_id_from_name(self, name):
        for key, value in self.data.items():
            if name in value['name'].lower():
                return key
        return None

class NPC:
    def __init__(self, npc_data):
        self.name = npc_data['name']
        self.dialogue_id = npc_data['dialogue_id']
        self.location_id = npc_data['location_id']

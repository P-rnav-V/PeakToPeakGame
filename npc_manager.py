class NPC:
    def __init__(self, npc_data):
        self.id = npc_data.get('id', '')
        self.name = npc_data.get('name', '')
        self.description = npc_data.get('description', '')
        self.dialogue_id = npc_data.get('dialogue_id', '')
        self.location_id = npc_data.get('location_id', '')

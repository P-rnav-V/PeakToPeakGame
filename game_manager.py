import json
from npc import NPC

with open('assets/npcs.json', 'r') as file:
    npc_data = json.load(file)

npc_list = [NPC(npc) for npc in npc_data.values()]
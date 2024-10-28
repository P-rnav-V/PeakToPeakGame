from game_manager import GameManager
from dialogue_manager import DialogueManager
from quest_manager import QuestManager
from player_manager import Player
from map_manager import MapManager
from combat_manager import CombatManager
from npc_manager import NPC
from item_manager import item_definitions
import json

# Initialize DialogueManager and QuestManager
dialogue_manager = DialogueManager('assets/dialogue.json')
player = Player(item_definitions)
quest_manager = QuestManager()
map_manager = MapManager(player.current_map)



with open('assets/npcs.json', 'r') as npc_file:
    npc_data = json.load(npc_file)

npc_list = []
for npc_id, npc_info in npc_data.items():
    npc_list.append(NPC(npc_info))

combat_manager = CombatManager(player, map_manager, npc_list)  # Instantiate the combat manager


if player:
    game_manager = GameManager(npc_list, dialogue_manager, quest_manager, map_manager, combat_manager)
    map_manager.describe_location(player, npc_list)

    # Main game loop
    while True:
        command = input("Enter command (e.g., 'go north', 'talk to NPC'): ")
        print()
        game_manager.process_command(player, quest_manager, command)
else:
    print("Error: Player data could not be loaded.")

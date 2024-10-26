from game_manager import GameManager
from dialogue import DialogueManager
from quest_manager import QuestManager
from player_manager import load_player_data
from map_manager import MapManager
from npc import NPC
import json

# Initialize DialogueManager and QuestManager
dialogue_manager = DialogueManager('assets/dialogue.json')
player = load_player_data('assets/player_data.json')
quest_manager = QuestManager('assets/quests.json')

player.quest_manager = quest_manager
map_manager = MapManager(player.current_map)

# Load NPCs (move this logic from game_manager.py to main.py)
with open('assets/npcs.json', 'r') as npc_file:
    npc_data = json.load(npc_file)
    npc_list = {npc_id: NPC(npc) for npc_id, npc in npc_data.items()}

# Initialize GameManager with both managers
if player:
    game_manager = GameManager(npc_list, dialogue_manager, quest_manager, map_manager)

    map_manager.describe_location(player, npc_list)

    # Main game loop
    while True:
        command = input("Enter command (e.g., 'go north', 'talk to NPC'): ")
        game_manager.process_command(player, command)
else:
    print("Error: Player data could not be loaded.")

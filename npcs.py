import json
from dialogue import start_conversation  # Import start_conversation from dialogue

# Load NPC data from the JSON file
def load_npcs():
    with open("json/npcSouth.json", encoding='utf-8') as f:
        return json.load(f)

# Handle talking to an NPC
def talk_to_npc(npc_name_or_title, player_data, npcs_data, dialogue_data, locations_data):
    current_location = player_data['location_id']
    location = next(loc for loc in locations_data if loc['id'] == current_location)

    if 'npcs' in location and location['npcs']:
        try:
            # Find the NPC by partial match in title or name
            npc = next(npc for npc in npcs_data if (
                (npc_name_or_title.lower() in npc['name'].lower() and npc['id'] in player_data.get('known_npcs', [])) or
                (npc_name_or_title.lower() in npc['title'].lower() and npc['id'] not in player_data.get('known_npcs', []))
            ) and npc['id'] in location['npcs'])

            # If the NPC was unknown, reveal their real name after this conversation
            if npc['id'] not in player_data.get('known_npcs', []):
                player_data.setdefault('known_npcs', []).append(npc['id'])
                print(f"You now know the true name of the {npc['title']}: {npc['name']}")

            # Start the conversation using the NPC's ID
            start_conversation(npc['id'], player_data, npcs_data, dialogue_data)
        except StopIteration:
            print(f"No NPC matching '{npc_name_or_title}' is present.")
    else:
        print("There are no NPCs to talk to in this location.")



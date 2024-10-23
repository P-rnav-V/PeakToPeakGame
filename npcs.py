import json
from dialogue import start_conversation  # Import the start_conversation function from dialogue

def load_npcs():
    """
    Loads NPC (Non-Player Character) data from a JSON file.
    
    The JSON file contains data related to all NPCs in the game, such as
    their names, titles, dialogue, and other relevant information.
    
    Returns:
        list: A list of dictionaries, where each dictionary represents an NPC
              with properties such as 'id', 'name', 'title', and location-specific information.
    """
    with open("json/npcSouth.json", encoding='utf-8') as f:
        return json.load(f)


def talk_to_npc(npc_name_or_title, player_data, npcs_data, dialogue_data, locations_data, quest_data):
    """
    Talks to an NPC, trying to match their name or title.
    """
    current_location = player_data['location_id']
    
    # Ensure locations_data is a dictionary or list of dicts
    location = locations_data.get(current_location)
    if location is None:
        print(f"Location with ID {current_location} not found.")
        return

    if 'npcs' in location and location['npcs']:
        try:
            # Try to find an NPC by matching either their name (if known) or title (if unknown)
            npc = next(npc for npc in npcs_data if (
                # Match NPC by name if they are known to the player
                (npc_name_or_title.lower() in npc['name'].lower() and npc['id'] in player_data.get('known_npcs', [])) or
                # Match NPC by title if they are not yet known to the player
                (npc_name_or_title.lower() in npc['title'].lower() and npc['id'] not in player_data.get('known_npcs', []))
            ) and npc['id'] in location['npcs'])  # Ensure the NPC is in the current location

            # If the NPC is unknown, reveal their real name after the conversation
            if npc['id'] not in player_data.get('known_npcs', []):
                player_data.setdefault('known_npcs', []).append(npc['id'])  # Add NPC to known list
                print(f"You now know the true name of the {npc['title']}: {npc['name']}")  # Inform the player

            # Start the conversation using the NPC's ID
            start_conversation(npc['id'], player_data, npcs_data, dialogue_data, quest_data)
        
        except StopIteration:
            print(f"No NPC matching '{npc_name_or_title}' is present.")
    else:
        print("There are no NPCs to talk to in this location.")


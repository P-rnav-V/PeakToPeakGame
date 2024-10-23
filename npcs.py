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
    Handles interactions with an NPC in the player's current location. The player can
    attempt to talk to an NPC by name or title. If the NPC is unknown, their true name
    is revealed after the first conversation.

    Args:
        npc_name_or_title (str): The name or title of the NPC the player wants to talk to.
        player_data (dict): The current state of the player, including known NPCs and location.
        npcs_data (list): A list of dictionaries containing all NPC data in the game.
        dialogue_data (dict): Predefined dialogue data for NPC interactions.
        locations_data (list): A list of dictionaries containing all location data in the game.

    Behavior:
        - Searches for an NPC in the player's current location by matching their name or title.
        - If an NPC is found, the player's conversation with the NPC is initiated.
        - If the NPC was previously unknown (matched by title), their name is revealed and added to the player's known NPCs.
        - If no matching NPC is found, or if there are no NPCs in the location, an error message is displayed.
    """
    # Get the player's current location ID
    current_location = player_data['location_id']
    # Find the current location data based on the location ID
    location = next(loc for loc in locations_data if loc['id'] == current_location)

    # Check if there are any NPCs present at the current location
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
            # If no matching NPC is found, inform the player
            print(f"No NPC matching '{npc_name_or_title}' is present.")
    else:
        # If there are no NPCs at the current location
        print("There are no NPCs to talk to in this location.")

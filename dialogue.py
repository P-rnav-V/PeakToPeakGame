import json

def load_dialogue():
    """
    Loads dialogue data from a JSON file.
    
    This function reads the dialogue data, which includes NPC greetings,
    conversation branches, and player dialogue options. The data is expected
    to be structured in a way that allows NPCs to have multiple conversation
    paths based on the player's choices.

    Returns:
        dict: A dictionary containing dialogue data, where each key represents 
              a dialogue ID and the value contains branches and options for conversations.
    """
    with open("json/dialogue.json", "r", encoding='utf-8') as f:
        return json.load(f)


def start_conversation(npc_id, player_data, npcs_data, dialogue_data, quest_data):
    """
    Initiates a conversation with an NPC using their ID and handles branching dialogues.
    
    This function retrieves the NPC by their ID, starts the conversation with a greeting,
    and allows the player to select from a list of dialogue options. It also manages
    branching dialogue paths, quest-giving, and conversation termination.

    Args:
        npc_id (int): The unique identifier for the NPC the player is talking to.
        player_data (dict): The current state of the player, including active quests and progress.
        npcs_data (list): A list of NPC data, each represented as a dictionary.
        dialogue_data (dict): A dictionary containing predefined dialogue paths for NPCs.

    Behavior:
        - Displays an NPC's greeting message when the conversation starts.
        - Presents dialogue options to the player and handles the player's input.
        - Handles dialogue branching, where the player's choice can lead to new options.
        - Ends the conversation if the player selects a farewell option.
        - Adds a new quest to the player's quest log if an option triggers a quest.
    """
    # Retrieve the NPC and their dialogue by ID
    npc = next(n for n in npcs_data if n['id'] == npc_id)
    dialogue = dialogue_data[npc['dialogue_id']]
    
    # Start the conversation with the NPC's greeting
    print(f"{npc['name']}: {dialogue['greeting']}")
    input("\n(Press Enter to continue...)\n")  # Pause for player to read the greeting
    
    current_branch = dialogue  # Start at the root of the dialogue tree
    continue_talking = True  # Control the conversation loop
    
    # Main conversation loop
    while continue_talking:
        # Display dialogue options for the player to choose from
        print("\nWhat do you want to say?")
        for idx, option in enumerate(current_branch['options'], 1):
            print(f"{idx}. {option['text']}")  # Show each option with a corresponding number
        
        # Get player's choice
        choice = int(input("\nChoose an option: ")) - 1
        selected_option = current_branch['options'][choice]
        
        # Display the NPC's response to the player's choice
        print(f"{npc['name']}: {selected_option['response']}")
        input("\n(Press Enter to continue...)\n")  # Pause for player to read the response
        
        # Check if the player chose a farewell option to end the conversation
        if 'farewell' in selected_option:
            continue_talking = False
            break  # Exit the conversation loop
        
        # Move to the next branch of the conversation if specified
        if 'next' in selected_option:
            current_branch = dialogue['branches'][selected_option['next']]
        else:
            current_branch = dialogue  # Return to the root if no further branches exist
        
        # Handle quest-giving if the selected option initiates a quest
        if 'give_quest' in selected_option:
            if 'give_quest' in selected_option:
                add_quest(selected_option['give_quest'], player_data, quest_data)

def add_quest(quest_id, player_data, quest_data):
    print("Current quests:", player_data.get('quests', []))  # Debugging line

    """
    Adds a quest to the player's quest log.
    
    Args:
        quest_id (str): The ID of the quest being added.
        player_data (dict): The player's data, including their current quests.
        quest_data (dict): The quest data for the game, including quest objectives and rewards.
    
    Behavior:
        - Checks if the player already has the quest.
        - If not, adds the quest to the player's quest log with the status 'in_progress'.
    """
    # Check if the player already has the quest
    if any(quest['quest_id'] == quest_id for quest in player_data['quests']):
        print(f"You already have the quest: {quest_data[quest_id]['name']}")
        return

    # Add the quest to the player's quest log
    new_quest = {
        "quest_id": quest_id,
        "status": "in_progress",
        "objectives": quest_data[quest_id]['objectives']
    }
    player_data['quests'].append(new_quest)
    print(f"New quest added: {quest_data[quest_id]['name']}")
    print("Updated quests:", player_data['quests'])

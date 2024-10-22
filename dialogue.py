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


def start_conversation(npc_id, player_data, npcs_data, dialogue_data):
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
            give_quest(selected_option['give_quest'], player_data)


def give_quest(quest_id, player_data):
    """
    Adds a quest to the player's quest log when an NPC offers a quest.

    Args:
        quest_id (str): The unique identifier of the quest being given.
        player_data (dict): The player's current state, including their quest log.

    Behavior:
        - Adds the specified quest to the player's list of active quests.
        - Prints a message indicating that a new quest has been added.
    """
    # Append the new quest to the player's active quests
    player_data['quests'].append({"quest_id": quest_id, "status": "in_progress"})
    print(f"\nNew quest added: {quest_id}")

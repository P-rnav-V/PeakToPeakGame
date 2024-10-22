import json

# Load dialogue data from JSON
def load_dialogue():
    with open("json/dialogue.json", "r", encoding='utf-8') as f:
        return json.load(f)

# Start a conversation with an NPC
def start_conversation(npc_id, player_data, npcs_data, dialogue_data):
    npc = next(n for n in npcs_data if n['id'] == npc_id)
    dialogue = dialogue_data[npc['dialogue_id']]
    
    print(f"{npc['name']}: {dialogue['greeting']}")
    input("\n(Press Enter to continue...)\n")  # Pause after greeting
    
    current_branch = dialogue
    continue_talking = True
    
    while continue_talking:
        print("\nWhat do you want to say?")
        for idx, option in enumerate(current_branch['options'], 1):
            print(f"{idx}. {option['text']}")
        
        choice = int(input("\nChoose an option: ")) - 1
        selected_option = current_branch['options'][choice]
        
        # Display NPC response
        print(f"{npc['name']}: {selected_option['response']}")
        input("\n(Press Enter to continue...)\n")
        
        # Check if the player chose to say goodbye
        if 'farewell' in selected_option:
            continue_talking = False
            break
        
        # Check if there's a next branch
        if 'next' in selected_option:
            current_branch = dialogue['branches'][selected_option['next']]
        else:
            current_branch = dialogue  # Return to the root options after completing a branch

        # Handle quest giving if it applies
        if 'give_quest' in selected_option:
            give_quest(selected_option['give_quest'], player_data)



# Function to handle giving quests to the player
def give_quest(quest_id, player_data):
    player_data['quests'].append({"quest_id": quest_id, "status": "in_progress"})
    print(f"\nNew quest added: {quest_id}")

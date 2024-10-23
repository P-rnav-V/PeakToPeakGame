import json

def load_quest():
    """
    Loads quest data from the specified JSON file.
    
    The JSON file contains all the quest details, such as
    name, descriptions, and conditions to complete the quest.
    
    Returns:
        list: A list of dictionaries, where each dictionary represents a location
              with its properties like 'name', 'description', 'objectives', and 'rewards'.
    """
    with open("json/quests.json", encoding='utf-8') as f:
        return json.load(f)
    
def show_quests(player_data, quest_data):
    if not(player_data["quests"]):
        print("You have no active quests.")
        input("\n(Press Enter to continue...)\n")  # Pause for player to read the quest list
        return
    
    print("Current Quests:")
    for quest in player_data["quests"]:
        quest_details = quest_data[quest["quest_id"]]
        print(f"\nQuest: {quest_details["name"]}")
        print(f"Description: {quest_details["description"]}")
        print(f"Status: {quest["status"]}")
        
        print("Objectives:")
        for obj in quest['objectives']:
            status = "Completed" if obj['completed'] else "Incomplete"
            print(f"- {obj['description']} [{status}]")
            
    input("\n(Press Enter to continue...)\n")  # Pause for player to read the quest list
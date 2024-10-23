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
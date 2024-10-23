import json

def load_map(map_file):
    """
    Loads a map from a JSON file.
    
    Args:
        map_file (str): The name of the JSON file containing the map data.
        
    Returns:
        dict: A dictionary representing the map.
    """
    with open(f"json/{map_file}", encoding='utf-8') as f:
        return json.load(f)
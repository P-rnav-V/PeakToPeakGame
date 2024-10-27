quest_001 = {
    "id": "quest_001",
    "name": "The Missing Amulet",
    "description": "Find the missing amulet and return it to John the Trader.",
    "objectives": [
      {
        "objective_id": 1,
        "description": "Talk to John the Trader",
        "npc_id": "npc_001",    
        "status": "not_started" 
      },
      {
        "objective_id": 2,
        "description": "Find the amulet in the cave",
        "location_id": "location_002",  
        "item_id": "item_001",          
        "status": "not_started"
      },
      {
        "objective_id": 3,
        "description": "Return the amulet to John the Trader",
        "npc_id": "npc_001",
        "status": "not_started"
      }
    ],
    "rewards": {
      "experience": 100,
      "items": [
        {
          "item_id": "item_002",        
          "quantity": 1
        }
      ]
}

quest_list = {
    "Quest 1": quest_001
}

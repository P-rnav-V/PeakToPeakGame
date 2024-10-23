
npc_001 = {
    "id": "npc_001",
    "name": "John the Trader",
    "description": "A friendly trader who sells useful items.",
    "dialogue": {
      "greeting": "Hello, traveler!",
      "quest_offer": "I have a task for you.",
      "quest_reminder": "Have you finished the task?",
      "farewell": "Good luck on your journey."
    },
    "inventory": [
      {
        "item_id": "item_001",
        "quantity": 2
      },
      {
        "item_id": "item_002",
        "quantity": 1
      }
    ],
    "quest_id": "quest_001",  
    "location_id": "location_001"  
}

npc_002 = {
    "id": "npc_002",
    "name": "Elena the Warrior",
    "description": "A fierce warrior known for her temper.",
    "dialogue": {
      "greeting": "What do you want?",
      "quest_offer": "Prove your strength to me.",
      "quest_reminder": "Still waiting for you to prove yourself.",
      "farewell": "Come back stronger."
    },
    "inventory": [
      {
        "item_id": "item_003",
        "quantity": 1
      }
    ],
    "quest_id": "quest_002",  
    "location_id": "location_002"  
}

npc_003 = {
    "id": "npc_003",
    "name": "Sir K.D. Duckworth",
    "description": """Renowned poet that can be often heard outside 
    the popular locations reciting his poems""",
    "dialogue": {
        "greeting": "",
        "farewell": "",
        
    },
    "inventory":[
        {
            
        }
    ]

}
ncp

#these will contain the npcs for each village can be retrived by each village file
north_village_npcs = [npc_001]
east_village_npcs = []
west_village_npcs = []
south_village_npcs = []
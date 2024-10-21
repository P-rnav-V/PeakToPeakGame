north_village_npcs = {}
east_village_npcs = {}
west_village_npcs = {}
south_village_npcs = {}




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
    "name": "Ashmyr the Alchemist",
    "description": "A powerful alchemist with a strong accent",
    "dialogue":{
        "greeting": "Who art thou?",
        "quest_offer": "You shalt do something for me.",
        "quest_reminder": "Art thou slacking?",
        "farewell": "Improve thyself henceforth."
    },
    "inventory": [
        {
            "item_id": "item_003",
            "quantity": 3
            }
        ],
    "quest_id": "quest_003",
    "location_id": "location_003"
}

npc_004 = {
    "id": "npc_004",
    "name": "Dyddler the Riddler",
    "description": "A very nice and calm guy who will give you riddles",
    "dialogue":{
        "greeting": "WHAT DO YOU WANT OF ME?",
        "quest_offer": "Riddle me this...",
        "quest_reminder": "CAN YOU NOT SOLVE THIS??",
        "farewell": "BECOME SMARTER NEXT TIME"
    },
    "inventory": [
        {
            "item_id": "item_006",
            "quantity": 2
            }
        ],
    "quest_id": "quest_005",
    "location_id": "location_004"
}



locations = [
    {
        "id": room_slaver_market,
        "name": "Karakorum Central Slaver Market",
        "description": "You just arrived in the central slave market of Karakorum, it is a famous slave trading town in the region where nomads bring captured POWs and civlians for sale, you are confronted by the stench of corpses and loud slave traders, you are approached by a slave trader who offers a reward if you bring back his run-away slave.",
        "directions": {
        "north": "Noble's House",
         "west" : "Dungeon",
        "east": "Town Military Barracks",
        "south": "Mist zone 2"}
    },
    {
        "id": room_nobles_house,
        "name": "Nobles House",
        "description": "You enter this settlements richest noble's massive Villa which overlooks the whole settlement, He is the towns richest slaver and controls most of the business here. You gaze at his beautiful garden and slaves of all kinds. You sre then lead to meet him in his central home and are greeted by his guards.",
        "directions": {
        "north": "Town Outer Courtyard",
        "south": "Karakorum Central Slaver Market",
        "east": "Blacksmith",
        "west": "haunted mansion",}
        },
    {
        "id": room_haunted_mansion,
        "name": "Haunted Mansion",
        "description": "You enter the haunted mansion, you are greeted by the sight of cobwebs and damaged old furniture, it is now night time and you hear strange screeching sounds from the kitchen infront of you.",

        "directions": {"east": "Nobles House",
                       "north": "Kitchen"}
    },
    {
        "id": room_kitchen,
        "name": "kitchen",
        "description": "As you enter the room, you are confronted by the horrifying spirit haunting the noble's family, it leaps towards you with the intention of harm.",

        "directions": {"east": "Nobles House",
                       "south": "haunted mansion"}
    },
    {
        "id": blacksmith,
        "name": "Blacksmith",
        "description": "You enter the local blacksmiths shop, he has his own collection of siLver and iron swords scavenged from old battlefields.",
        "directions": {"west": "Nobles House"}
    },
    { "id": room_outer_courtyard,
        "name": "Town Outer Courtyard",
        "description": "You enter the outer court yard and witness the mighty walls, barracks and witness the soldiers train martial arts and classic Sword fighting. On your front, you see the large Northern gate fiercely guarded by two giants.",
        "directions": {"north": "Mist zone 3", "south": "Nobles House", "east": "Thiefs layer"}
    },
    {"id": theifs_layer,
     "name": "Thief's layer",
     "description": "You enter the thiefs layer, you see a large group of thieves, they are surrounded by a fierce wall of guards.",
     "directions": {"west": "Town Outer Courtyard"}
     },
]
{}
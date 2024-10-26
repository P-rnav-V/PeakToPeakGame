location_id = [
    {
        "id": "room_slaver_market",
        "name": "Karakorum Central Slaver Market",
        "description": "You just arrived in the central slave market of Karakorum, it is a famous slave trading town in the region where nomads bring captured POWs and civilians for sale, you are confronted by the stench of corpses and loud slave traders, you are approached by a slave trader who offers a reward if you bring back his run-away slave.",
        "directions": {
            "north": "Noble's House",
            "west": "Dungeon",
            "east": "Town Military Barracks",
            "south": "Mist zone 2"
        }
    },
    {
        "id": "room_nobles_house",
        "name": "Nobles House",
        "description": "You enter this settlements richest noble's massive Villa which overlooks the whole settlement. He is the town's richest slaver and controls most of the business here. You gaze at his beautiful garden and slaves of all kinds. You are then led to meet him in his central home and are greeted by his guards.",
        "directions": {
            "north": "Town Outer Courtyard",
            "south": "Karakorum Central Slaver Market",
            "east": "Blacksmith",
            "west": "Haunted Mansion"
        },
        items : {"healing_potion"}
    },
    {
        "id": "room_haunted_mansion",
        "name": "Haunted Mansion",
        "description": "You enter the haunted mansion, you are greeted by the sight of cobwebs and damaged old furniture, it is now night time and you hear strange screeching sounds from the kitchen in front of you.",
        "directions": {
            "east": "Nobles House",
            "north": "Kitchen"
        }
    },
    {
        "id": "room_kitchen",
        "name": "Kitchen",
        "description": "As you enter the room, you are confronted by the horrifying spirit haunting the noble's family, it leaps towards you with the intention of harm.",
        "directions": {
            "south": "Haunted Mansion"
        }
    },
    {
        "id": "room_blacksmith",
        "name": "Blacksmith",
        "description": "You enter the local blacksmith's shop, he has his own collection of swords scavenged from old battlefields.",
        "directions": {
            "west": "Nobles House"
        }
    },
    {
        "id": "room_outer_courtyard",
        "name": "Town Outer Courtyard",
        "description": "You enter the outer courtyard and witness the mighty walls, and see the soldiers train martial arts and classic sword fighting. In front of you, you see the large Northern gate fiercely guarded by two giants.",
        "directions": {
            "north": "Mist zone 3",
            "south": "Nobles House",
            "east": "Thief's layer",
            "west": "Elven Mages Tower"
        }
    },
    {
        "id": "room_thiefs_layer",
        "name": "Thief's Layer",
        "description": "You enter the thief's layer, you see a large group of thieves, they are surrounded by a fierce wall of guards.",
        "directions": {
            "west": "Town Outer Courtyard"
        },
        "items": {"elven_herbs"}
    },
    {
        "id": "room_elven_mage_tower",
        "name": "Elven Mage's Tower",
        "description": "You enter the large tower and after climbing the long spiral staircase, you enter the mysterious alchemist's room. The strange smells of mage magic and potions give you a headache, in front of you appears an elven mage, one of the last of her kind.",
        "directions": {
            "east": "Town Outer Courtyard"
        },
        "items": {"healing_potion"}
    },
    {
        "id": "room_dungeon",
        "name": "Dungeon",
        "description": "You enter the Dungeon, a weird guard with a large mole on his nose approaches you. As you observe the surroundings you witness the horrifying torture of escaped slaves and prisoners at the hands of the guards.",
        "directions": {
            "east": "Karakorum Central Slaver Market"
        },
        "items": {armor_types["armor_bone_mingan"]}
    },
    {
        "id": "room_military_barracks",
        "name": "Town Military Barracks",
        "description": "You enter the military barracks, you see a large group of soldiers gathering in the center for their daily exercise, you see their barracks and are amazed by the bad condition of the buildings especially since the soldiers of this settlement are known to be the best across these lands. Infront you the head officer's quarters guarded by a ferocious beast.",
        "directions": {
            "west": "Karakorum Central Slaver Market"
        },
        "items": {"heirloom_sword"}
    }
]

location_id = {
    "Karakorum Central Slaver Market": "room_slaver_market",
    "Nobles House": "room_nobles_house",
    "Haunted Mansion": "room_haunted_mansion",
    "Kitchen": "room_kitchen",
    "Blacksmith": "room_blacksmith",
    "Town Outer Courtyard": "room_outer_courtyard",
    "Thief's layer": "room_thiefs_layer",
    "Elven Mage's Tower": "room_elven_mage_tower",
    "Dungeon": "room_dungeon",
    "Town Military Barracks": "room_military_barracks"
}

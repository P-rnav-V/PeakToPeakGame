from npcs.py import  *

village_north = {
        "id": "village_north",
        "name": "Vouri Järvi",
        "description": "Village themed around Winter",
        "directions": {
            "south": "village_east"
        },
        "npcs": [],  
        "items": [{}]
    }

village_east = {
        "id": "village_east",
        "name": "Autumn Village",
        "description": "Village themed around Autumn.",
        "directions": {
            "north": "village_north",
            "west": "village_west"
        },
        "npcs": [],   
        "items": [{}]
}

village_west =  {
        "id": "village_west",
        "name": "Summer Village",
        "description": "Village themed around Summer.",
        "directions": {
            "east": "village_east",
            "south": "village_south"
        },
        "npcs": [],     
        "items": [{}]
}

village_south = {
        "id": "village_south",
        "name": "Spring Village",
        "description": "Village themed around Spring.",
        "directions": {
            "north": "village_west"
        },
        "npcs": [],     
        "items": [{}]
}

location_list = {
    "North Village": village_north,
    "East Village": village_east,
    "West Village": village_west,
    "South Village": village_south
}

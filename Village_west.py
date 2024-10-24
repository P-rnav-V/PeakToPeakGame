from items_west import *
room_lobby = {
    "name": "lobby",
    "description": "You are standing in a grand and luxurious lobby. \n"
                   "The receptionist is busy at the front desk.\n"
                   " There are several paths leading to different areas.",
    "exits": {"west": "hallway", "north": "bar", "east": "square"},
    "items": [],
    "npc": ["Receptionist", "lost_trash_can", "trash_can"],
    "puzzles": [],
    "enemies": []
}

room_hallway = {
    "name": "hallway",
    "description": "This is a hallway with several rooms.\n"
                   " At the end of the hall, there is a locked chest that requires solving a puzzle to open.",
    "exits": {"west": "room", "east": "lobby", "north": "warehouse", "south": "exhibition"},
    "items": [],
    "npc": ["riddle_can"],
    "puzzles": ["puzzle_1"],
    "enemies": []
}

room_room = {
    "name": "room",
    "description": "This is a private room, and inside you find an important task item.",
    "exits": {"east": "hallway","314159":"hidden room"},
    "items": [task_item],
    "npc": [],
    "puzzles": [],
    "enemies": []
}

room_bar = {
    "name": "bar",
    "description": "You step into the bar, where the bartender is busy behind the counter.",
    "exits": {"south": "lobby", "north": "lake"},
    "items": [],
    "npc": ["Bartender", "self_esteem_can"],
    "puzzles": [],
    "enemies": []
}

room_lake = {
    "name": "lake",
    "description": "...",
    "exits": {"south": "bar"},
    "items": [Salted_fish_sea_Emperor],
    "npc": ["Trash_can"],
    "puzzles": [],
    "enemies": []
}

room_square = {
    "name": "square",
    "description": "This is a lively square, and several peoples     are wandering about.",
    "exits": {"west": "lobby", "north": "theater", "east": "mall"},
    "items": [],
    "npc": ["anxious_can", "Trash_can"],
    "puzzles": ["square_puzzle"],
    "enemies": []
}

room_theater = {
    "name": "theater",
    "description": "This is a quiet theater. The stage is empty.",
    "exits": {"south": "square"},
    "items": [],
    "npc": ["strict_can"],
    "puzzles": [],
    "enemies": []
}

room_mall = {
    "name": "mall",
    "description": "You've entered the mall, but its contents have yet to be decided.",
    "exits": {"west": "square"},
    "items": [],
    "npc": ["test_npc", "Trash_can", "jack_can", "greedy_can"],
    "puzzles": [],
    "enemies": []
}

room_warehouse = {
    "name": "warehouse",
    "description": "You've entered the warehouse",
    "exits": {"south": "hallway","north":"dungeon"},
    "items": [],
    "npc": ["gang_can"],
    "puzzles": [],
    "enemies": []
}

room_exhibition = {
    "name": "exhibition",
    "description": "You've entered the exhibition",
    "exits": {"north": "hallway"},
    "items": [],
    "npc": ["philosophy_can", "archimecan"],
    "puzzles": [],
    "enemies": []
}

room_dungeon = {
    "name": "dungeon",
    "description": "You've entered the dungeon",
    "exits": {"east": "warehouse"},
    "items": [item1],
    "npc": ["philosophy_can", "archimecan"],
    "puzzles": [],
    "enemies": []
}

room_hidden = {
    "name": "hidden room",
    "description": "You've entered the hidden room",
    "exits": {"east": "room"},
    "items": [golden_garbage,item2],
    "npc": [],
    "puzzles": [],
    "enemies": []
}

rooms = {
    "lobby": room_lobby,
    "hallway": room_hallway,
    "room": room_room,
    "bar": room_bar,
    "lake": room_lake,
    "square": room_square,
    "theater": room_theater,
    "mall": room_mall,
    "warehouse": room_warehouse,
    "exhibition": room_exhibition,
    "dungeon":room_dungeon,
    "hidden room": room_hidden
}

# Enemy definitions

goblin = {
    "id": "monster_000",
    "name": "Goblin",
    "health": 30,
    "damage": 5
}

ghoul = {
    "id": "mist_ghoul",
    "name": "Ghoul",
    "desc": """You encounter a creature that looks human but upon further inspection you
    realize something horrific. Their skin is a pale green-blue...""",
    "health": 40,
    "damage": 45
}

vampire = {
    "id": "vampire",
    "name": "Vampire",
    "desc": """You felt a chill creep down your neck. You see a man, strong, tall, muscular,
    wearing a pitch-black cloak with fangs that reveal his true nature.""",
    "health": 45,
    "damage": 67
}

shadow_mimic = {
    "id": "mimic",
    "name": "Shadow Mimic",
    "desc": """Your shadow detaches itself from your feet and forms into a three-dimensional
    shape resembling you, ready to fight.""",
    "health": 30,
    "damage": 29
}

mist_demon = {
    "id": "demon",
    "name": "Mist Demon",
    "desc": """Your breathing feels strained. A creature made of thick purple gas with glowing eyes
    stares at you, ready to take over your body.""",
    "health": 34,
    "damage": 45
}

mist_bandit_south = {
    "id": "mist_bandit_south",
    "name": "Mist Bandit (South)",
    "description": "A rogue bandit lurking in the southern mists, known for ambushing travelers.",
    "health": 40,
    "damage": 15
}

mist_bandit_far_east = {
    "id": "mist_bandit_far_east",
    "name": "Mist Bandit (Far East)",
    "description": "A cunning bandit operating in the far eastern part of the mists, a skilled fighter and dangerous foe.",
    "health": 50,
    "damage": 18
}

targaryen = {
    "id": "targaryen",
    "name": "Targaryen",
    "description": "A fearsome and highly skilled warrior, responsible for the deaths of villagers. Targaryen is a dangerous opponent.",
    "health": 70,
    "damage": 25
}

ancient_ghost = {
    "id": "ancient_ghost",
    "name": "Ancient Ghost",
    "description": "A terrifying ghost summoned by an ancient elven curse. It haunts the mansion, seeking revenge.",
    "health": 45,
    "damage": 20
}

clay_person_fight = {
    "id": "monster_004_fight",
    "name": "Clay Human (Fight)",
    "desc": """A clay figure resembling a human, prepared to attack.""",
    "health": 50,
    "damage": 50
}

clay_person_encounter = {
    "id": "monster_004_encounter",
    "name": "Clay Human (Encounter)",
    "desc": """A strange clay figure offers to sell you goods but will attack if provoked.""",
    "health": 32,
    "damage": 45
}

lost_soldier = {
    "id": "soldier",
    "name": "Lost Soldier",
    "desc": """A heavily-armored man holding a dagger approaches you, fear and bloodlust in his eyes.""",
    "health": 24,
    "damage": 31
}

merkit_bandit = {
    "id": "merkit_bandit",
    "name": "Merkit Bandit",
    "desc": """A tall man with a beard and adorned in metal ornaments, eager to add your belongings to his collection.""",
    "health": 20,
    "damage": 52
}


witch = {
    "id": "witch",
    "name": "Witch",
    "desc": """You hear a cackle and see a woman with a large broom and frizzy white hair emerge from the mist.""",
    "health": 40,
    "damage": 35
}

Mountain_Overlord ={
    "id":"Mountain_Overlord",
    "name": "Mountain Overlord",
    "desc": """The Overlord of the mountain.being feared by all who dare to speak his name. 
            Born from stone and storm, he is an embodiment of the mountain's wrath, eternal and unyielding. 
            His gaze is said to wither life itself, and his presence alone can summon avalanches that crush all beneath. 
            No mortal has seen his face and lived to tell the tale, for he is both the guardian and executioner of the mountain’s secrets.""",
    "health":250,
    "damage":20
}


# Enemy dictionary for lookup by ID
enemy_definitions = {
    "goblin": goblin,
    "mist_ghoul": ghoul,
    "vampire": vampire,
    "mimic": shadow_mimic,
    "demon": mist_demon,
    "clay_person": clay_person_fight,
    "soldier": lost_soldier,
    "merkit_bandit": merkit_bandit,
    "ancient_ghost": ancient_ghost,
    "witch": witch,
    "mist_bandit_south": mist_bandit_south,
    "mist_bandit_far_east": mist_bandit_far_east,
    "targaryen": targaryen,
    "Mountain_Overlord": Mountain_Overlord
}
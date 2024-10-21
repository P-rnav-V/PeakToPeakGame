import enemy_attacks from actions.py

monster =[
    goblin, ghoul, vampire
]
encounter = {}

goblin ={
        "id" : "monster_001"
        "name" : "Goblin"
} 

ghoul ={
    "id": "monster_002"
    "name": "Ghoul"
    "attacks": [enemy_attacks[0], enemy_attacks[1]]
    "actions":[]
    "mana":45
    }

vampire ={
    "id": "monster_003"
    "name": "Vampire"
    "attacks": [enemy_attacks[2], enemy_attacks[3]]
    "actions":[]
    "mana": 67
}



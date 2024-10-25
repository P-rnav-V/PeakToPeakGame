from actions.py import enemy_attacks

goblin ={
        "id" : "monster_000",
        "name" : "Goblin",
} 

ghoul ={
    "id": "monster_001",
    "name": "Ghoul",
    "desc": """You encounter a creature that looks human but upon further inspection you
             realise something horrific. Their skin is a pale green blue. The type you would see
             in a pool of water that was slowly getting infected. Their skin had holes filled with
             squirming parasites and worms. You recoil in disgust hoping that none from them will
             enter your suit. The last thing about them terrifies you. This person or foul creature is
             as transparent as the thinnest fog, as if they were almost a part of it. By god! Why did you
             not recoginze it by now? It's a ghoul and it's coming in to attack!""",
    "attacks": [enemy_attacks[0], enemy_attacks[1]],
    "actions":[],
    "hp": 40,
    "mana":45,
    "xp": 34,
    "gold": 37
    }

vampire ={
    "id": "monster_002",
    "name": "Vampire",
    "desc": """You felt a chill creep down your neck. You heard something squeak behind you. 
            As you move forward you see a man. A man with a figure that was well built considering
            the environment. Too well built. He stood tall, had long hair that flowed like silk.
            He was muscular enough that he could probably lift a boar, but you felt as if he could carry
            more. He was wearing a well tailored suit that suffered no damage and was cleaner than anything
            in the world. His pitch black cloak was levitating. He smiled with you and his snow white teeth
            showed his long fangs. A vampire, and he appears to be hungry!""",
    "attacks": [enemy_attacks[2], enemy_attacks[3]],
    "actions":[],
    "hp": 45,
    "mana": 67,
    "xp" : 54,
    "gold": 56
}

shadow_mimic ={
    "id": "monster_003",
    "name": "Shadow Mimic",
    "desc": """You feel something touch your feet. You look behind you and all you see is your shadow.
            You then look up to see if maybe something flew over, but all you see is the dim sun trying
            to shine through the gas. Wait! The sun is far too dim to create such a clear shadow beneath
            your feet. You see no other light source. You look at your shadow in disbelief. It moves on its own.
            Waving back to you and it seperates from your feet. It gains form from its 2d self into the third
            dimension. It resembles you, if you were made of nothing but darkness itself. It pulls out something
            that's like your sword. You ready yourself, to fight yourself!""",
    "attacks": [enemy_attacks[4], enemy_attacks[5]],
    "actions":[],
    "hp": 30,
    "mana": 35,
    "xp": 29,
    "gold": 39
}

mist_demon ={
    "id":"monster_005",
    "name":"Mist Demon"
}

clay_person_fight ={
    #if possible make this an npc that can sell to player but can be turned into an encounter if player messes up
    "id": "monster_004",
    "name" : "Clay Human",
    "desc": """""",
    "attacks":[],
    "actions":[],
    "hp": 50,
    "mana":32,
    "xp": 45,
    "gold" : 50

}

clay_person_encounter = {
    #if possible make this an npc that can sell to player but can be turned into an encounter if player messes up
    "id": "monster_004",
    "name" : "Clay Human",
    "desc": """You encounter a strange rock stand, carved in a way that implied an expert had done it.
                bizzare considering that it would be nearly impossible to create this without first
                making it in a nearby town then lugging it down the mountain side. You apporach it and
                a strange woman seems to be incharge of it. She has a wide grin with teeth that look
                heavily stained, but are also somehow the shinniest teeth you've seen in the region.
                
                What will you ask her?""",
    "attacks":[],
    "actions":[],
    "mana":32,
    "xp": 45,
    "gold" : 50
}


encounter = {
    clay_person_encounter
    
}

boss = {

}

monster =[
    goblin, ghoul, vampire, shadow_mimic, clay_person_fight
]
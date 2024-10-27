from actions.py import enemy_attacks

goblin ={
        "id" : "monster_000",
        "name" : "Goblin",
} 

ghoul ={
    "id": "mist_ghoul",
    "name": "Ghoul",
    "desc": """You encounter a creature that looks human but upon further inspection you
             realise something horrific. Their skin is a pale green blue. The type you would see
             in a pool of water that was slowly getting infected. Their skin had holes filled with
             squirming parasites and worms. You recoil in disgust hoping that none from them will
             enter your suit. The last thing about them terrifies you. This person or foul creature is
             as transparent as the thinnest fog, as if they were almost a part of it. By god! Why did you
             not recoginze it by now? It's a ghoul and it's coming in to attack!""",

    "health": 40,
    "damage":45
    }

vampire ={
    "id": "vampire",
    "name": "Vampire",
    "desc": """You felt a chill creep down your neck. You heard something squeak behind you. 
            As you move forward you see a man. A man with a figure that was well built considering
            the environment. Too well built. He stood tall, had long hair that flowed like silk.
            He was muscular enough that he could probably lift a boar, but you felt as if he could carry
            more. He was wearing a well tailored suit that suffered no damage and was cleaner than anything
            in the world. His pitch black cloak was levitating. He smiled with you and his snow white teeth
            showed his long fangs. A vampire, and he appears to be hungry!""",
    "health": 45,
    "damage": 67
}

shadow_mimic ={
    "id": "mimic",
    "name": "Shadow Mimic",
    "desc": """You feel something touch your feet. You look behind you and all you see is your shadow.
            You then look up to see if maybe something flew over, but all you see is the dim sun trying
            to shine through the gas. Wait! The sun is far too dim to create such a clear shadow beneath
            your feet. You see no other light source. You look at your shadow in disbelief. It moves on its own.
            Waving back to you and it seperates from your feet. It gains form from its 2d self into the third
            dimension. It resembles you, if you were made of nothing but darkness itself. It pulls out something
            that's like your sword. You ready yourself, to fight yourself!""",
    "health": 30,
    "damage": 29
}

mist_demon ={
    "id":"demon",
    "name":"Mist Demon",
    "desc":"""Your breathing feels strained. As if each breath is becoming harder and harder. You feel like you 
                are breathing in a weird mixture of smoke and water. The pain of the fluid filling your lungs is
                a pain you hope to not feel again. You look around and see a creature made of the thick purple gas
                and two glowing eyes staring at you. It wants to take over your body, you need to fight before it can do so!""",
    "health": 34,
    "damage":45
}

clay_person_fight ={
    #if possible make this an npc that can sell to player but can be turned into an encounter if player messes up
    "id": "monster_004",
    "name" : "Clay Human",
    "desc": """""",
    "attacks":[],
    "actions":[],
    "h": 50,
    "mana":32,
    "xp": 45,
    "damage" : 50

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
    "health":32,
    "damage": 45,
}

lost_soilder = {
    "id":"soilder",
    "name":"Lost Soilder",
    "desc":"""As you walk you hear another persons footsteps. They sounded heavy. As the steps got louder and louder,
                your heart began to beat faster and faster. Their breathing became audible and you turn around to see
                a man with armour with missing pieces covering him. He was holding up a dagger towards you. You can see
                his fear in the way  he holds up the blade but that does not decieve you as you see the bloodlust in his eyes.""",
    "health":24,
    "damage":31

}

merkit_bandit = {
    "id":"merkit_bandit",
    "name":"Merkit Bandit",
    "desc":"""In a large thick coat appproached a person. They were carrying a sword in one hand and had a slingshot in
                the other. He was tall and had a thick beard. He was clad in several metal oranments, some his own, 
                alot were not. It looks like he wants to add some of your item to his attire. You could still see the
                red of his previous endevour.""",
    "health": 20,
    "damage":52
}

anciet_ghost = {
    "id":"ancient_ghost",
    "name":"Anciet Ghost",
    "desc":"""You hear rattling of the shackles and a loud gasp nearby. A haunting presence is felt behind you.
            It decides to become more obvious to your eyes. A ghost, and one who looks to have left the mortal coil
            for a long time. It had shackles attached to its arms and legs. They looked like they were used as sewing
            for the entites limbs to hold them together. Its skin was a seering iron red and it's pours were spilling out
            ectoplasam. There were runes on its back that were glowing a contrasting blue. They were in a language that
            looked like it had been spoken in well over a century and had particles flowing around them.""",
    "health": 34,
    "damage":42
}

witch ={
    "id":"witch",
    "name":"Witch",
    "desc":"""You hear a cackle ahead of you. It scratched your ears in an uncomfortable way. You see a wizz go past you.
            The laughing gets louder and you hear a loud wooden thud. From the mist emarges a woman with large broom.
            The strands on the broom looked exactly the same as her hair as thet both grew out in a wild pattern and were standing up straight.
            Her frizzy white hair and long nose that had pimples and boils covering it was what made you recognize the witch.""",
    "health":48,
    "damage":34
}

ice_crow = {
    "id":"ice_crow",
    "name":"The Giant Ice Crow",
    "desc":"""You hear flapping in the clouds. Snow and frost starts flying around in a swirl away from one locations. First its claws land down on the ground.
            Next you see its giant wings flap down on the ground. Its wingspan was large enough to over the enitre ton hall but the feathers were as big as a
            chickens tail feather. Its body was pure white and large as it also had a beak made of the deepest blue ice in the region. It screeched and you felt your
            earddrums burst. It was a giant ice crow. It was using its powers and shedding a large amount of feathers to create the cloud cover. You need to kill it now
            to save this place!""",
    "damage": 130,
    "health":1230
}

encounter = {
    clay_person_encounter
    
}

boss = ice_crow


monster =[
    goblin, ghoul, vampire, shadow_mimic, clay_person_fight
]
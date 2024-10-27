Slaver_Town_Dialogues ={
    "dialogue_noble_slaver": {
        "greeting": "Greetings, I have heard of tales of your exploits across the lands and I am aware of your background as a bounty hunter, we have alot to talk about.",
        "options": [
            {
                "text": "Who am i speaking to?",
                "response": "Ah yes, apologies for not introducing myself properly, I am an Accadian noble, I am known far and wide as the slaver of the last of the elves of mithlgaard.",
                "next": "about_slavery"
            },
            {
                "text": "You have quite a beautiful mansion.",
                "response": "Thank you, this mansion was built by enslaved elven architects from all corners of the known world. Its a pity how their craft is dying out.",
                "next": "curse_of_the_elven_mists"
            },
            {
                "text": "I am at your service my lord.",
                "response": "Good, I was not expecting you to be such a gentlemen, considering your a bounty hunter.",
                "next": "offer_quest"
            },
            {
                "text": "We can continue our discussion later.",
                "response": "Have a good day, bounty hunter.",
                "farewell": True

            }
        ],
        "branches": {
            "about_slavery": {
                "response": "My family has been in the business of slavery for generations, the nomads of the northern grasslands with whom I trade regularly pillage settlements in the south and that is how I acquire my abundant supply of slaves.",
                "options": [
                    {
                        "text": "You seem to have quite a close relation with the nomads.",
                        "response": "They are hardy and unruly but also incredibly industrious, hard lands breed hard people i guess."
                    },
                    {
                        "text": "I better be on my way now.",
                        "response": "Farewell, traveler.",
                        "farewell": True
                    }
                ]
            },
            "curse_of_the_elves": {
                "response": "One of the houses in my mansions's compound has some sort of creature living in it that has killed every slave and worker of mine who has ettempted to enter it.",
                "options": [
                    {
                        "text": "Do you know what it is?",
                        "response": "I suspect it is an elven ghost that has attached itself to the house due to some elven curse."
                    },
                    {
                        "text": "Does it have any weakness that you are aware of?",
                        "response": "Not that I am aware of although I imagine your armor and sword should be the best one available in town inorder to slay this beast."
                    },
                    {
                        "text": "Goodbye.",
                        "response": "Until next time, traveler.",
                        "farewell": True
                    }
                ]
            },
            "offer_quest": {
                "response": "There is an ancient ghost haunting one of mansions. I suspect it might be due to an ancient elven curse. I shall reward you handsomely if you slay it traveller.",
                "options": [
                    {
                        "text": "I’ll take the bounty.",
                        "response": "Good. Return to me when the job’s done.",
                        "give_quest": "quest_ghost_slayer"
                    },
                    {
                        "text": "I’m not ready yet.",
                        "response": "Then we have nothing more to discuss for now."
                    },
                    {
                        "text": "Goodbye.",
                        "response": "Until next time, traveler.",
                        "farewell": True
                    }
                ]
            }
        }
    },
    "dialogue_elven_mage": {
        "greeting": "Welcome to my store, I have a large collection of potions crafted from elven magic if your interested.",
        "options": [
            {
                "text": "Could you tell me how you ended up here?",
                "response": "I dont even know you, but since you ask, I was adopted by a family here who initially bought me as a slave, I had learnt this elven craft of potion making before my kingdom was attack by the Radovidian army.",
            },
            {
                "text": "Your elven herbs seem to be running low.",
                "response": "Its because the caravans coming from the remaining Elven hideouts in the northern boreal forests get attacked regularly by the nomads who are getting more desperate.",
                "next": "Herb_info"
            },
            {
                "text": "Im willing to help you with supplies in exchange for rewards.",
                "response": "I would actually love that, you may very well be a blessing in disguise.",
                "next": "offer_quest"
            },
            {
                "text": "Goodbye.",
                "response": "Until next time, traveler.",
                "farewell": True
            }
        ],
        "branches": {
            "herb_info": {
                "response": "Despite the disrupted trade routes, a good potion maker can use any local herb to make a useful potion.",
                "options": [
                    {
                        "text": "Teach me more.",
                        "response": "you can find twinkle bushes in mist zones that can be useful for making potions for immunity to the toxic mist."
                    },
                    {
                        "text": "That is incredible, who would have thought that the salvation to the mist lay in the mist itself.",
                        "response": "Sometimes, the light can emerge from the darkest of places."
                    },
                    {
                        "text": "Goodbye.",
                        "response": "Until next time, traveler.",
                        "farewell": True
                    }
                ]
            },
            "offer_quest": {
                "response": "In the thiefs layer, they keep large stocks of stolen elven goods, I believe you will be able to find a large batch of fresh elven herbs.",
                "options": [
                    {
                        "text": "I’ll do it.",
                        "response": "Good. But be careful, they might have some guards on active duty, even at night.",
                        "give_quest": "quest_elven_herbs"
                    },
                    {
                        "text": "That sounds too dangerous.",
                        "response": "Then perhaps it is not the task for you."
                    },
                    {
                        "text": "Goodbye.",
                        "response": "Until next time, traveler.",
                        "farewell": True
                    }
                ]
            }
        }
    },
    "dialogue_subutai": {
        "greeting": "Greetings traveller, you have just arrived at the workshop of the finest blacksmith across the mistlands. If you want, I can show you my vast collection of armor and weapons.",
        "options": [
            {
                "text": "I need a weapon.",
                "response": "A weapon? worry not for you are at the right place friend.",
                "next": "get_weapon"
            },
            {
                "text": "How did you become a blacksmith?",
                "response": "I was a nomad living on the steppe but I unfortunately lost one of my legs while my camp was getting raided by rivals, unfortunately I was forced to leave that lifestyle. Here I am now.",
                "next": "blacksmith_life"
            },
            {
                "text": "I’ve seen one of your posters in the settlement and I'm willing to do the job in exchange for a reward.",
                "response": "A sword that was given to me by my father was forcefully taken from me by one of the high ranking officers who lives in the military barracks.",
                "next": "offer_quest"
            },
            {
                "text": "Goodbye.",
                "response": "May the spirit of Tengri be with you.",
                "farewell": True
            }
        ],
        "branches": {
            "get_weapon": {
                "response": "Here, take this sword. It has been forged by the finest craftsmen in the far eastern lands.",
                "options": [
                    {
                        "text": "Thank you.",
                        "response": "Just don’t bring it back dull, or I’ll have words with you."
                    },
                    {
                        "text": "I was hoping for something stronger.",
                        "response": "Stronger? Ha! You won’t last long enough to need anything stronger if you can’t handle this."
                    },
                    {
                        "text": "Goodbye.",
                        "response": "Until next time.",
                        "farewell": True
                    }
                ]
            },
            "blacksmith_life": {
                "response": "I was one of the best blacksmiths and was the chief blacksmith for the Tangut empire. But political turmoil and power struggles forced me to take my skills elsewhere.",
                "options": [
                    {
                        "text": "What type of political turmoil.",
                        "response": "Because of my disability, I was no longer as respected as in the past and when the king died, his brothers started fighting for the throne and regarded me as a threat to their power."
                    },
                    {
                        "text": "You seem proud of your craft.",
                        "response": "Ofcourse I am, when I was a nomad, I used to travel to distant lands and learnt the blue prints for different sword and armor designs from different peoples and kingdoms."
                    },
                    {
                        "text": "Goodbye.",
                        "response": "Until next time.",
                        "farewell": True
                    }
                ]
            },
            "offer_quest": {
                "response": "The senior officers quarters are always guarded by a beast which he raised himself, you might have to fight it to retrieve the sword. Your lucky since the officer has recently left for negotiations with a rival settlement.",
                "options": [
                    {
                        "text": "I’ll get it.",
                        "response": "Good. Don’t come back until you’ve got what I need.",
                        "give_quest": "quest_father_sword"
                    },
                    {
                        "text": "That sounds dangerous.",
                        "response": "Then it seems you are not as hardy as you appear."
                    },
                    {
                        "text": "Goodbye.",
                        "response": "Farewell.",
                        "farewell": True
                    },
                ]
            }
        }
    },
    "dialogue_temujin": {
        "greeting": "Thank you for freeing me, from these Merkit robbers.",
        "options": [
            {
                "text": "How did you end up here.",
                "response": "I was enslaved by a rival and sent here to rot in a cage.",
                "next": "temujin_background"
            },
            {
                "text": "Do you need help? or can you manage on your own from here?",
                "response": "My wife, Borte, she is the love of my life, she was brought here in chains aswell. I will repay you if you rescue her.",
                "next": "offer_quest"
            },
            {
                "text": "I have to leave now, stay hidden and find a way out of town.",
                "response": "May the spirit of Tengri be with you.",
                "farewell": True
            }
        ],
        "branches": {
            "temujin_background": {
                "response": "I was the chief of a powerful nomadic confederation but my former blood brother Jamukha turned rival raised an army against me, most of my men and family are dead, I only have my wife Borte left.",
                "options": [
                    {
                        "text": "Do you plan on one day getting your revenge.",
                        "response": "Most of the tribes of the Northern Steppe are loyal to me, I just need to escape here with Borte and the steppe tribes will be unified."
                    },
                    {
                        "text": "Have a safe journey to your homeland.",
                        "response": "I will, and I will remember your help traveller.",
                        "farewell": True
                    }
                ]
            },
            "offer_quest": {
                "response": "I heard one of the Merkit guards mention that she was being held in the settlement's dungeon, I am too week to fight since these Merkit robbers beat me every day, but becareful, you might have to fight a guard or two.",
                "options": [
                    {
                        "text": "I’ll do my best.",
                        "response": "Thank you traveller, if you manage to save her, I shall summon an old Shaman spell and grant you with a spirit armor called Tengris spirit.",
                        "give_quest": "quest_borte_rescue"
                    },
                    {
                        "text": "I am afraid I can not help you.",
                        "response": "Thats a pity but as a nomad I cannot beg. You have made your decision and I respect it."
                    },
                    {
                        "text": "Farewell Temujin, I hope you find a way to save her.",
                        "response": "I will. I'll fight entire kingdoms single handedly if I have to to rescue her.",
                        "farewell": True
                    },
                ]
            }
        }
    },
    "dialogue_borte": {
        "greeting": "Thank you for freeing me, who sent you stranger?",
        "options": [
            {
                "text": "Temujin",
                "response": "I knew he would send help, he vowed to me on the day of our marriage that he would always keep me safe.",
                "next": "temujin_condition"
            },
            {
                "text": "Temujin did, I have to leave now, stay hidden and find a way out of town.",
                "response": "May the spirit of Tengri be with you.",
                "farewell": True
            }
        ],
        "branches": {
            "temujin_condition": {
                "response": "Was Temujin alright, how was is health?",
                "options": [
                    {
                        "text": "He looked malnourished and it appears they regularly beat him.",
                        "response": "I swear once I escape, I wont spare a single one of those Merkits."
                    },
                    {
                        "text": "He is alive and thats all that matters, now escape before its too late!",
                        "response": "I will, and I will remember your help traveller.",
                        "farewell": True
                    }
                ]
            }
        }
    }}


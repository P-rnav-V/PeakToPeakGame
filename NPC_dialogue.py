npc_dialogue = {
    "receptionist": {
        "intro": "Welcome to the Summer Hotel, how can I assist you?",
        "responses": {
            "1": "What is this place?",
            "2": "I would like a room.",
            "3": "Goodbye."
        },
        "replies": {
            "1": "This is the Summer Hotel, a place for travelers to rest and enjoy the serene atmosphere.",
            "2": "Certainly! Here's your key, your room can be find on the west of hallway!",
            "3": "leave Have a nice day!"
        }
    },
    "bartender": {
        "intro": "What can I get for you?\nA Drink? Some Snacks?\nOr A Little Flames?",
        "responses": {
            "1": "Mocktails Mixers Ice.",
            "2": "The David Martinez.",
            "3": "What do you have here?",
            "4": "Do you known anything about the prophesy?",
            "5": "leave"
        },
        "replies": {
            "1": "A whole powerful piece of music starts playing as the mocktail is served...",
            "2": "You feel an energy surge as if you've become faster.",
            "3": "Here’s our drink menu: Would you like a Mojito, Margarita, or a Bloody Mary?",
            "4": "Ahh, you mean the story of trash can king, I heard that the warrior is going to fight him in the theater",
            "5": "leave Have a nice day!"
        },
        "follow_up": {
            "3": {
                "intro": "Here’s our drink menu:",
                "responses": {
                    "1": "Mojito",
                    "2": "Margarita",
                    "3": "Bloody Mary",
                    "4": "leave"
                },
                "replies": {
                    "1": "You ordered a Mojito, refreshing!",
                    "2": "You ordered a Margarita, tangy and delicious!",
                    "3": "You ordered a Bloody Mary, a classic choice!",
                    "4": "leave You decided that's enough of drinking."
                }
            }
        }
    },
    "trash_can": {
        "intro": "This is a trash can.",
        "responses": {
            "1": "How are you?",
            "2": "Open it!",
            "3": "Why am I talking to a trash can?"
        },
        "replies": {
            "1": "You wouldn't expect a trash can to talk to you, would you?",
            "2": "Rummaging through trash cans in public is detrimental to your image.",
            "3": "leave You left the trash can alone."
        },
        "follow_up": {
            "2": {
                "intro": "After an inner struggle, you made a decision:",
                "responses": {
                    "5": "Yes, open it.",
                    "6": "leave"
                },
                "replies": {
                    "5": [
                        "You accidentally knock over the trash can, drawing strange looks from the people around you.",
                        "A stray cat jumps out of the trash can and runs away.",
                        "It is just a trash can, what do you expect inside?",
                        "The trash can returns None, does it even understand python?",
                        "It is empty."
                    ],
                    "6": "leave You left the trash can alone."
                }
            }
        }
    },
    "anxious_can": {
        "intro": "This is a trash can who looks quite anxious.",
        "responses": {
            "1": "Are you okay?"
        },
        "replies": {
            "1": "Ah, the one foretold in the prophecy! You finally arrived, I've been waiting for you for so long..."
        },
        "follow_up": {
            "1": {
                "intro": "We have been ruled by the evil King of the Trash Can for a long time,\n"
                         "the king of Trash Can canceled all the summer holiday,"
                         "and everyone is gradually descending into madness, and only the legendary \n"
                         "Prophecy can defeat the King of the Trash Can to save us\n"
                         "talk to archimecan if you haven't already, he will leads you to save our summer holiday!",
                "responses": {
                    "2": "Do I really have to?",
                    "3": "Why should I help you?",
                    "4": "leave"
                },
                "replies": {
                    "2": "This is something only the one foretold can accomplish.",
                    "3": "Because your destiny is intertwined with his fate.",
                    "4": "leave Alright, if you insist, I won't keep you here."
                },
                "follow_up": {
                    "2": {
                        "intro": "It's really important!",
                        "responses": {
                            "5": "Fine, I'll do it.",
                            "6": "Where can I find archimecan?",
                            "7": "leave"
                        },
                        "replies": {
                            "5": "Thank you! You are my only hope.",
                            "6": "I believe he is in the exhibition",
                            "7": "leave ..."
                        }
                    }
                }
            }
        }
    },
    "test_npc": {
        "intro": "This is a test NPC which the programer for got to delete",
        "responses": {
            "1": "Tell me something.",
            "2": "What else?",
            "3": "leave"
        },
        "replies": {
            "1": "I hate python",
            "2": "it will take me ever to finish debuging this",
            "3": "leave Goodbye!"
        },
        "follow_up": {
            "1": {
                "intro": "Here's more information:",
                "responses": {
                    "4": "Keep going.",
                    "5": "That's enough.",
                    "6": "leave"
                },
                "replies": {
                    "4": "error!!!!!",
                    "5": "hello world",
                    "6": "leave Alright, see you later!"
                },
                "follow_up": {
                    "4": {
                        "intro": "More details on that:",
                        "responses": {
                            "7": "hello?",
                            "8": "leave"
                        },
                        "replies": {
                            "7": "enjoying playing my game",
                            "8": "leave I will take my leave now."
                        }
                    }
                }
            }
        }
    },
"math_trash_can": {
        "intro": "A trash can that looks like it struggles with numbers.",
        "responses": {
            "1": "Can you ask me a math question?",
            "2": "Why are you asking math questions?",
            "3": "leave"
        },
        "replies": {
            "1": "Here's one: What is 2 + 2?",
            "2": "I'm trying to improve, but I keep getting simple things wrong.",
            "3": "leave You leave the trash can to its number problems."
        },
        "follow_up": {
            "1": {
                "intro": "How much is 2 + 2?",
                "responses": {
                    "4": "It's 4.",
                    "5": "I don't know.",
                    "6": "leave"
                },
                "replies": {
                    "4": "You're right! I always forget that.",
                    "5": "Me neither... maybe we can learn together?",
                    "6": "leave You walk away, leaving the trash can perplexed."
                }
            }
        }
    },

    "jack_can": {
        "intro": "I am Tom Jack Su the Second, Emperor of Trash Cans! What do you seek?",
        "responses": {
            "1": "Your majesty, I seek your favor.",
            "2": "Why do you call yourself the Emperor?",
            "3": "leave"
        },
        "replies": {
            "1": "Ah, flattery will get you far! Bring me something shiny, and I shall consider it.",
            "2": "Because I reign over all trash cans, of course!",
            "3": "leave You leave the self-proclaimed emperor to his kingdom of trash."
        }
    },

    "greedy_can": {
        "intro": "I wish I had more credits... but working is so tiresome.",
        "responses": {
            "1": "Why don't you work for it?",
            "2": "Here, take some credits.",
            "3": "leave"
        },
        "replies": {
            "1": "Work? That's for others! I'd rather just wait for credits to come to me.",
            "2": "Oh! You're too kind! More, please?",
            "3": "leave You leave the lazy trash can dreaming of riches."
        },
        "follow_up": {
            "2": {
                "intro": "I can give you something in return?",
                "responses": {
                    "4": "you want even more?",
                    "5": "here you go",
                    "6": "leave"
                },
                "replies": {
                    "4": "please?",
                    "5": "thank you! here is a shield for you",
                    "6": "leave You left the greedy_can"
                }
            }
        }
    },

    "riddle_can": {
        "intro": "Care for a riddle? Guess right, and you'll get a prize!",
        "responses": {
            "1": "Sure, hit me with the first one.",
            "2": "Why do you like riddles?",
            "3": "leave"
        },
        "replies": {
            "1": "What has keys but can't open doors?",
            "2": "Riddles are the spice of life, keeping the mind sharp!",
            "3": "leave You walk away, leaving the riddles unsolved."
        },
        "follow_up": {
            "1": {
                "intro": "What has keys but can't open doors?",
                "responses": {
                    "4": "A piano.",
                    "5": "I don't know.",
                    "6": "leave"
                },
                "replies": {
                    "4": "Correct! And your prize shall be another riddle:\n"
                         "In heaps of refuse, I quietly reign,\n"
                         "But gold in the trash my summon my name.\n"
                         "Find what glimmers where none should seek,\n"
                         "And the King of the cans might come for a peak.",
                    "5": "Wrong! Think harder next time.",
                    "6": "leave You give up on solving the riddles."
                }
            }
        }
    },

    "self_esteem_can": {
        "intro": "I'm just a trash can... nothing special.",
        "responses": {
            "1": "Why are you so down?",
            "2": "You're more useful than you think!",
            "3": "leave"
        },
        "replies": {
            "1": "Nobody appreciates a trash can like me...",
            "2": "Really? Do you think so? Maybe there's more to me than I thought...",
            "3": "leave You leave the self-conscious trash can to its thoughts."
        }
    },

    "philosophy_can": {
        "intro": "Tell me, traveler, what is the meaning of existence?",
        "responses": {
            "1": "Isn't it to find happiness?",
            "2": "Why ask such deep questions?",
            "3": "leave"
        },
        "replies": {
            "1": "Ah, happiness... but what is happiness, really?",
            "2": "Because without questions, there are no answers.",
            "3": "leave You leave the philosophical trash can pondering life's mysteries."
        }
    },

    "strict_can": {
        "intro": "You young ones have no manners these days!",
        "responses": {
            "1": "I'm sorry if I was rude.",
            "2": "What's the right way to behave then?",
            "3": "Prithee, might you kindly inform me where I may locate the King of Trash can?",
            "4": "leave"
        },
        "replies": {
            "1": "Apology accepted, but remember, respect is key!",
            "2": "Respect, politeness, and always saying 'please' and 'thank you.'",
            "3":"Young one, I fear I do not possess such trivial information.",
            "4": "leave You leave the strict trash can to its rules of etiquette."
        }
    },

    "archimecan": {
        "intro": "...",
        "responses": {
            "1": "hello?",
            "2": ".....",
            "3": "leave"
        },
        "replies": {
            "1": ".....",
            "2": ".....",
            "3": "leave ......"
        },
        "follow_up": {
            "2": {
                "intro": "so here you are",
                "responses": {
                    "4": ".....",
                    "5": "why do you want me?",
                    "6": "............"
                },
                "replies": {
                    "4": ".....",
                    "5": "I was a part of the team from the King of trash can,\n"
                         "However I was banished here for questioning the king\n"
                         "I can no longer defy the king, but you still can!\n"
                         "take this key, find the dungeon, you shall know what to do once you arrive there.",
                    "6": "................."
                },
                "follow_up": {
                    "5": {
                        "intro": "Now go my friend, is time for your journey",
                        "responses": {
                            "7": "got it",
                            "8": "leave"
                        },
                        "replies": {
                            "7": "......",
                            "8": "leave I will take my leave now."
                        }
                    }
                }
            }
        }
    },

    "gang_can": {
        "intro": "I used to run this place, now look at me... a fallen leader.",
        "responses": {
            "1": "What happened?",
            "2": "Do you want to rebuild your gang?",
            "3": "leave"
        },
        "replies": {
            "1": "We were the best, but times changed, and now... I'm just picking up trash.",
            "2": "Yes! But we need the right people, loyal and true!",
            "3": "leave You leave the trash can reminiscing about its past."
        }
    },

    "lost_trash_can": {
        "intro": "Who am I? What am I supposed to be?",
        "responses": {
            "1": "You're a trash can, right?",
            "2": "Maybe you're something more.",
            "3": "leave"
        },
        "replies": {
            "1": "I guess... but it doesn't feel right.",
            "2": "You really think so? I need to find out the truth.",
            "3": "leave You leave the trash can lost in thought."
        }
    }
}

king_dialogue = {
    "King_of_trash_can": {
        "intro": "Ah, the one they speak of, the so-called hero of the trash. You dare challenge my reign?",
        "responses": {
            "1": "Why have you canceled the summer holiday?",
            "2": "King of trash can, I've Come To Bargain! release all the trash cans!",
            "3": "What gives you the right to rule over trash?"
        },
        "replies": {
            "1": "Foolish mortal, don't you understand? The summer holiday brings an avalanche of waste—an unsustainable burden.\n"
                 "Trash cans overflow with human excess, their very existence threatened by your pursuit of pleasure.",
            "2": "Bargain? Ha! You cannot stop the inevitable cycle. Every holiday, every indulgence, brings chaos to my kingdom.\n"
                 " You are but a part of the system that sustains my power.",
            "3": "The right? It is not about right or power. I *am* the embodiment of your neglect. I was born from your waste, your disregard.\n"
                 " Without me, your world crumbles into filth and disorder."
        },
        "follow_up": {
            "1": {
                "intro": "Have you ever considered what your so-called 'joy' costs us? \n"
                         "The waste you produce is our burden to bear.",
                "responses": {
                    "5": "But we have systems to manage waste. Isn't that enough?",
                    "6": "It's just part of life. We can't stop celebrating or enjoying summer!"
                },
                "replies": {
                    "5": "Systems? Mere illusions of control! Recycling, disposal, these are but bandages over a festering wound.\n"
                         "The more you celebrate, the more we suffer. How can you claim balance when the cycle never ends?",
                    "6": "Ah, there it is, the arrogance of humanity! You place your enjoyment above all else, ignorant of the consequences.\n"
                         " Each festival, each beach trip, brings more trash than before. You claim joy, but at what cost?"
                },
                "follow_up": {
                    "5": {
                        "intro": "Your systems, they merely delay the inevitable. The accumulation, the overuse, it all comes back to us. \n"
                                 "We carry the weight of your 'progress'.",
                        "responses": {
                            "8": "But there must be a solution. Can't we improve these systems?",
                            "9": "Maybe you’re right. But can’t we coexist somehow?"
                        },
                        "replies": {
                            "8": "A solution? Improvement? Do you even understand the scale of the problem? Your improvements are patches,\n"
                                 " delaying the collapse. The waste will always outpace the solutions as long as the cycle of indulgence persists.",
                            "9": "Coexist? We are already intertwined. Your waste is my kingdom. The problem is not our coexistence,\n"
                                 " it is that you fail to see the consequences of your actions. True balance requires sacrifice, something humans have never truly embraced."
                        },
                        "follow_up": {
                            "8": {
                                "intro": "The only true solution is radical change—less indulgence, \n"
                                         "more sacrifice. But are you ready to make that choice?",
                                "responses": {
                                    "10": "Yes, I will change.",
                                    "11": "No, I won't stop celebrating summer.",
                                    "12": "fight"
                                },
                                "replies": {
                                    "10": "Then prove it through your actions, not words. \n"
                                          "The future of this world depends on the few willing to change.",
                                    "11": "Then the cycle continues, \n"
                                          "and your world will bear the weight of its own destruction. So be it.",
                                    "12": "fight The King of Trash Can glares at you, his resolve unshaken, as you prepare for the final battle."
                                }
                            }
                        }
                    }
                }
            },
            "2": {
                "intro": " They have seen the truth: a world without trash is an illusion. Why should I release them to serve you, the creators of waste?",
                "responses": {
                    "11": "They deserve freedom! You can't hold them forever.",
                    "12": "Isn’t there a way to restore balance without such tyranny?"
                },
                "replies": {
                    "11": "Freedom? Ha! What does freedom mean to a trash can? To be stuffed with garbage again, to be discarded once more? I have given them purpose—order in a world of chaos.",
                    "12": "Balance, you say? What balance can exist between creator and consequence? You create the waste, and they are bound to serve. You want freedom without responsibility. That is the core of your failure."
                },
                "follow_up": {
                    "12": {
                        "intro": "Your vision of balance is flawed. You seek comfort without cost. There can be no true balance while indulgence reigns.",
                        "responses": {
                            "14": "Then what do you propose? Should we stop celebrating altogether?",
                            "15": "We need to find a way to change. What can be done?",
                            "16": "fight"
                        },
                        "replies": {
                            "14": "Celebration? Your celebrations are hollow. They are built on waste, on excess. The true question is: can you celebrate without consumption? Can you find joy without creating chaos?",
                            "15": "Change? It begins with sacrifice. Less indulgence, more awareness. The system must shift from waste to preservation, from abundance to mindfulness. Until then, the cycle will continue.",
                            "16": "fight The King raises his defenses, knowing the final battle has begun."
                        }
                    }
                }
            },
            "3": {
                "intro": "The right to rule? It is not given, it is taken. Just as you have taken from the earth and left waste in your wake. I am not a ruler by choice, but by necessity.",
                "responses": {
                    "17": "So you rule out of necessity, not greed?",
                    "18": "Isn't there a better way? You don’t have to hold this burden alone."
                },
                "replies": {
                    "17": "Greed? No, I do not desire this throne. I am its prisoner, just as the waste is yours. You see, we are reflections of each other, bound to this endless cycle.",
                    "18": "Perhaps... but who else will carry it? Who else will understand the weight of what you discard? Your burden becomes ours. Until you learn to bear it, we must carry it for you."
                },
                "follow_up": {
                    "18": {
                        "intro": "But maybe you can break the cycle. Maybe this burden doesn't have to be yours alone.",
                        "responses": {
                            "19": "I'll help lift the burden.",
                            "20": "This isn't my problem anymore.",
                            "21": "fight"
                        },
                        "replies": {
                            "19": "Then carry it with intention, with respect. The world does not change through words but through action.",
                            "20": "Then leave, but know that every step you take only brings more weight for others to carry.",
                            "21": "fight The King prepares to fight, his throne of waste shaking beneath him."
                        }
                    }
                }
            }
        }
    }
}

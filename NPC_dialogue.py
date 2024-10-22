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
            "2": "Certainly! Here's your key",
            "3": "leave Have a nice day!"
        }
    },
    "bartender": {
        "intro": "What can I get for you?\nA Drink? Some Snacks?\nOr A Little Flames?",
        "responses": {
            "1": "Mocktails Mixers Ice.",
            "2": "The David Martinez.",
            "3": "What do you have here?",
            "4": "leave"
        },
        "replies": {
            "1": "A whole powerful piece of music starts playing as the mocktail is served...",
            "2": "You feel an energy surge as if you've become faster.",
            "3": "Here’s our drink menu: Would you like a Mojito, Margarita, or a Bloody Mary?",
            "4": "leave Have a nice day!"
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
    "anxious_person": {
        "intro": "This is a person who looks quite anxious.",
        "responses": {
            "1": "Are you okay?"
        },
        "replies": {
            "1": "Ah, the one foretold in the prophecy! You finally arrived, I've been waiting for you for so long..."
        },
        "follow_up": {
            "1": {
                "intro": "Please take him back to me.",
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
                            "6": "I'm not sure about this.",
                            "7": "leave"
                        },
                        "replies": {
                            "5": "Thank you! You are my only hope.",
                            "6": "Every choice has consequences. Think carefully.",
                            "7": "leave I understand, perhaps it is for the best."
                        }
                    }
                }
            }
        }
    },
    "test_npc": {
        "intro": "This is a test NPC.",
        "responses": {
            "1": "Tell me something.",
            "2": "What else?",
            "3": "leave"
        },
        "replies": {
            "1": "test1",
            "2": "test2",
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
                    "4": "test3",
                    "5": "test4",
                    "6": "leave Alright, see you later!"
                },
                "follow_up": {
                    "4": {
                        "intro": "More details on that:",
                        "responses": {
                            "7": "Really?",
                            "8": "leave"
                        },
                        "replies": {
                            "7": "test5",
                            "8": "leave I will take my leave now."
                        }
                    }
                }
            }
        }
    }
}

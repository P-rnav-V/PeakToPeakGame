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
            "2": "Our rooms are comfortable and affordable. Would you like a standard or luxury suite?",
            "3": "leave"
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
            "3": "Here’s our menu: Drink 1, Drink 2, Drink 3. What would you like?",
            "4": "leave Have a nice day"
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
            "3": "leave"
        },
        "follow_up": {
            "2": {
                "intro": "After an inner struggle, you make a decision:",
                "responses": {
                    "5": "Yes, open it.",
                    "6": "leave."
                },
                "replies": {
                    "5": [
                        "You accidentally knock over the trash can, drawing strange looks from the people around you.",
                        "A stray cat jumps out of the trash can and runs away.",
                        "It is just a trash can, what do you expect inside?.",
                        "The trash can returns None,does it even understand python?",
                        "It is empty."
                    ],
                    "6": "leave"
                }
            }
        }
    }
}

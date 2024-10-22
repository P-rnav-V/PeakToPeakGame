def start_combat(player_data):
    enemy = {
        "name": "Goblin",
        "stats": {"health": 30, "attack": 5, "defense": 2},
        "actions": [
            {"action_name": "Slash", "action_type": "attack", "damage": 5},
            {"action_name": "Quick Dodge", "action_type": "dodge"}
        ]
    }

    while enemy["stats"]["health"] > 0 and player_data["stats"]["health"] > 0:
        print(f"{enemy['name']} is attacking!")
        player_action = input("Do you want to 'attack' or 'dodge'? ").lower()

        if player_action == "attack":
            print("You attack the goblin!")
            enemy["stats"]["health"] -= player_data["stats"]["strength"]
        elif player_action == "dodge":
            print("You dodge the attack!")
        
        # Enemy's turn
        enemy_action = enemy['actions'][0]
        if enemy_action['action_type'] == "attack":
            print(f"The {enemy['name']} uses {enemy_action['action_name']}!")
            player_data["stats"]["health"] -= enemy_action['damage']

        print(f"Your health: {player_data['stats']['health']}")
        print(f"Enemy health: {enemy['stats']['health']}")
    
    if player_data["stats"]["health"] <= 0:
        print("You were defeated.")
    else:
        print("You defeated the enemy!")

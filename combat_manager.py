from enemy_definitions import enemy_definitions


class CombatManager:
    def __init__(self, player, map_manager, npc_list):
        self.player = player
        self.map_manager = map_manager
        self.npc_list = npc_list

    def combat(self, enemy_id, current_room, previous_room):
        """Main combat loop between the player and an enemy."""
        enemy = enemy_definitions.get(enemy_id)
        if not enemy:
            print(f"Enemy with ID {enemy_id} not found.")
            return

        print(f"An enemy {enemy['name']} is in the room! (Health: {enemy['health']})")

        engage = input("Do you want to engage the enemy? (yes/no): ").strip().lower()
        if engage == "no":
            print("You retreated to the previous room.")

            # Find the direction that leads to the previous room
            direction_to_previous_room = None
            for direction, room_id in current_room['directions'].items():
                if room_id == previous_room:
                    direction_to_previous_room = direction
                    break

            if direction_to_previous_room:
                print(f"Moving back to {previous_room} via {direction_to_previous_room}.")
                self.map_manager.move_player(self.player, direction_to_previous_room, self.npc_list)
            else:
                print(f"Cannot retreat to {previous_room} from {current_room['name']}. No valid direction.")
            return

        while enemy['health'] > 0 and self.player.stats['health'] > 0:
            print(f"\nPlayer Health: {self.player.stats['health']}")
            print(f"Enemy Health: {enemy['health']}")

            action = input("\nChoose your action: 'attack', 'retreat', or 'i' to open inventory: ").strip().lower()

            if action == "attack":
                self.attack(enemy)
            elif action == "retreat":
                print("You retreated to the previous room.")

                # Find the direction that leads to the previous room
                direction_to_previous_room = None
                for direction, room_id in current_room['directions'].items():
                    if room_id == previous_room:
                        direction_to_previous_room = direction
                        break

                if direction_to_previous_room:
                    print(f"Moving back to {previous_room} via {direction_to_previous_room}.")
                    self.map_manager.move_player(self.player, direction_to_previous_room, self.npc_list)
                else:
                    print(f"Cannot retreat to {previous_room} from {current_room['name']}. No valid direction.")
                return
            elif action == "i":
                self.player.check_inventory()
            else:
                print("Invalid action. Choose again.")

            if enemy['health'] <= 0:
                print(f"\nYou defeated the {enemy['name']}!")
                if 'enemies' in current_room and enemy_id in current_room['enemies']:
                    current_room['enemies'].remove(enemy_id)
                    print(f"{enemy['name']} has been removed from the room.")
                else:
                    print(f"Could not remove {enemy['name']} from the room. Check room data.")

                self.update_quest_on_kill(enemy_id)

                break

            if self.player.stats['health'] <= 0:
                print("\nYou have been defeated. Game over.")
                return

    def attack(self, enemy):
        """Handle player attacking the enemy and enemy counter-attacking."""
        player_damage = self.player.stats['attack']
        enemy_damage = enemy['damage']

        # Deal damage to the enemy
        enemy['health'] -= player_damage
        print(f"\nYou dealt {player_damage} damage to {enemy['name']}.")

        if enemy['health'] > 0:
            # Enemy attacks back
            self.player.stats['health'] -= enemy_damage
            print(f"The {enemy['name']} dealt {enemy_damage} damage to you.")

        if enemy['health'] <= 0:
            print(f"The {enemy['name']} has been defeated.")
        if self.player.stats['health'] <= 0:
            print("You have fallen in combat.")

    def update_quest_on_kill(self, enemy_id):
        """Update player's quest progress when an enemy is killed."""
        for quest in self.player.quests['active_quests']:
            for objective in quest.get('objectives', []):
                if objective['type'] == 'kill' and objective['target'] == enemy_id:
                    # Increment the progress for this quest objective
                    objective['progress'] += 1
                    print(
                        f"Updated quest '{quest['name']}': Killed {objective['progress']} / {objective['amount']} {enemy_id}(s).")

                    # Check if the objective is completed
                    if objective['progress'] >= objective['amount']:
                        print(
                            f"Objective for quest '{quest['name']}' completed! Talk to the relevant NPC to hand it in.")
                    else:
                        print(f"Objective still in progress for quest '{quest['name']}'.")

                    # Save the player's progress after quest update
                    self.player.save()
                    return

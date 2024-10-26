import difflib, json


class GameManager:
    def __init__(self, npc_list, dialogue_manager, quest_manager, map_manager):
        self.npc_list = npc_list
        self.dialogue_manager = dialogue_manager
        self.quest_manager = quest_manager
        self.map_manager = map_manager

    def process_command(self, player, command):
        """Process player commands and route to appropriate handlers."""
        if command.startswith('go '):
            direction = command.split()[1]
            self.map_manager.move_player(player, direction, self.npc_list)

        elif command.startswith('talk to'):
            npc_name = command.replace('talk to', '').strip()
            self.talk_to_npc(npc_name, player)

        elif command.startswith("kill"):
            enemy_type = command[len("kill "):].strip()
            self.kill_enemy(player, enemy_type)

        elif command in ['inventory', 'inv'] or command.startswith('check inv'):
            player.check_inventory()

        elif command in ['quest log', 'quests', 'ql'] or command.startswith('quest') or command.startswith(
                'log'):
            player.display_quest_log()
            return

        elif command.startswith('add'):
            item_name = command[len("add "):].strip()
            player.add_item_to_inventory(item_name)
            player.save()

        elif command.startswith('remove'):
            item_name = command[len("remove "):].strip()
            player.remove_item(item_name)
            player.save()
        else:
            print("Unrecognized command.")

    def talk_to_npc(self, npc_name, player):
        current_location = self.map_manager.map_data[player.location_id]
        npcs_in_location = current_location.get('npcs', [])

        available_npcs = {npc_id: self.npc_list[npc_id].name
                          for npc_id in npcs_in_location if npc_id in self.npc_list}

        npc_names = list(available_npcs.values())
        close_match = difflib.get_close_matches(npc_name, npc_names, n=1,
                                                cutoff=0.6)

        if not close_match:
            for name in npc_names:
                name_parts = name.split()  # Split the NPC's name into parts (e.g., first and last name)
                partial_match = difflib.get_close_matches(npc_name, name_parts, n=1, cutoff=0.6)
                if partial_match:
                    close_match.append(name)
                    break

        if close_match:
            # Find the matching NPC ID
            matched_npc_name = close_match[0]
            matched_npc_id = next(npc_id for npc_id, name in
                                  available_npcs.items() if name == matched_npc_name)

            matched_npc = self.npc_list[matched_npc_id]
            print(f"Talking to {matched_npc.name}.")
            self.dialogue_manager.start_conversation(matched_npc, player, self.quest_manager)
        else:
            print(f"There is no NPC named '{npc_name}' here.")

    def kill_enemy(self, player, enemy_type):
        """Simulate killing an enemy and update quest progress."""
        print(f"Player defeated a {enemy_type}!")

        # Check if any active quest requires this enemy type to be killed
        for quest_id in player.quests['active_quests']:
            quest = self.quest_manager.get_quest_by_id(quest_id)

            # Loop through the objectives of the quest to check for kill type objectives
            for objective in quest.get('objectives', []):
                if objective['type'] == 'kill' and objective['target'] == enemy_type:
                    objective['progress'] += 1
                    print(
                        f"Progress for '{quest['name']}': {objective['progress']}/{objective['amount']} {enemy_type} killed.")

                    # Check if the quest is ready for completion
                    if self.quest_manager.check_quest_objectives_met(quest_id):
                        print(f"Quest '{quest['name']}' is ready to be handed in.")
                    player.save()
                    return  # Exit after updating the quest

        # If no quest was updated, it's just a regular enemy kill
        print(f"{enemy_type} defeated, but no quest requires it.")

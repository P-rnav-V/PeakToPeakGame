import difflib


class GameManager:
    def __init__(self, npc_list, dialogue_manager, quest_manager, map_manager):
        self.npc_list = npc_list
        self.dialogue_manager = dialogue_manager
        self.quest_manager = quest_manager
        self.map_manager = map_manager

    def process_command(self, player, command):
        """Process player commands and route to appropriate handlers."""
        command = command.lower()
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

        elif command in ['quest log', 'quests', 'ql'] or command.startswith('quest') or command.startswith('log'):
            player.display_quest_log()

        elif command.startswith('look at'):
            npc_name = command.replace('look at', '').strip()
            self.look_at_npc(npc_name, player)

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

    def kill_enemy(self, player, enemy_type):
        """Simulate killing an enemy and update quest progress."""
        print(f"Player defeated a {enemy_type}!")
        print(f"Loaded quests: {player.quests}")

        # Check if any active quest requires this enemy type to be killed
        for quest_id in player.quests['active_quests']:
            quest = self.quest_manager.get_quest_by_id(quest_id)
            print(f"Checking quest: {quest}")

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

    def get_closest_npc_name(self, npc_name, npc_list):
        """Return the NPC name that most closely matches the player's input."""
        npc_names = [npc.name.lower() for npc in npc_list]

        # Split NPC names into individual words for partial matching
        npc_words = []
        for name in npc_names:
            npc_words.extend(name.split())  # Split full name into words

        closest_matches = difflib.get_close_matches(npc_name.lower(), npc_words, n=1, cutoff=0.6)

        # Find the full NPC name containing the matched word
        if closest_matches:
            for npc in npc_list:
                if closest_matches[0] in npc.name.lower():
                    return npc.name  # Return the full NPC name

        return None

    def talk_to_npc(self, npc_name, player):
        # Filter NPCs based on the player's current location
        available_npcs = [npc for npc in self.npc_list if npc.location_id == player.location_id]

        # Check if any NPC in the current location matches the name (using fuzzy matching or exact matching)
        closest_npc_name = self.get_closest_npc_name(npc_name, available_npcs)

        if closest_npc_name:
            matched_npc = next(npc for npc in available_npcs if closest_npc_name.lower() == npc.name.lower())
            self.dialogue_manager.start_conversation(matched_npc, player, self.quest_manager)
        else:
            print(f"No NPC named '{npc_name}' found here.")

    def look_at_npc(self, npc_name, player):
        available_npcs = [npc for npc in self.npc_list if npc.location_id == player.location_id]

        closest_npc_name = self.get_closest_npc_name(npc_name, available_npcs)

        if closest_npc_name:
            matched_npc = next(npc for npc in available_npcs if closest_npc_name.lower() == npc.name.lower())
            print(f"{matched_npc.name}: {matched_npc.description}")
        else:
            print(f"Could not find an NPC named '{npc_name}' here.")

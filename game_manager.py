import difflib


class GameManager:
    def __init__(self, npc_list, dialogue_manager, quest_manager):
        self.npc_list = npc_list
        self.dialogue_manager = dialogue_manager
        self.quest_manager = quest_manager

    def process_command(self, player, command):
        """Process player commands and route to appropriate handlers."""
        if command.startswith('talk to'):
            npc_name = command.replace('talk to', '').strip()
            self.talk_to_npc(npc_name, player)

        elif command.startswith("kill"):
            enemy_type = command[len("kill "):].strip()
            self.kill_enemy(player, enemy_type)

        elif command in ['inventory', 'inv'] or command.startswith('check inv'):
            player.check_inventory()

        elif command.startswith('add'):
            item_name = command[len("add "):].strip()
            player.add_item(item_name)
            player.save()

        elif command.startswith('remove'):
            item_name = command[len("remove "):].strip()
            player.remove_item(item_name)
            player.save()
        else:
            print("Unrecognized command.")

    def talk_to_npc(self, npc_name, player):
        """Handle the conversation between the player and an NPC."""
        npc_names = [npc.name for npc in self.npc_list]

        # First, try to match by the full name.
        full_name_match = difflib.get_close_matches(npc_name, npc_names, n=1, cutoff=0.4)
        if full_name_match:
            matched_npc = next(npc for npc in self.npc_list if npc.name == full_name_match[0])
            print(f"Talking to {matched_npc.name}.")
            self.dialogue_manager.start_conversation(matched_npc, player, self.quest_manager)
            return

        # If full name match is not found, try partial match.
        possible_matches = []
        for npc in self.npc_list:
            name_parts = npc.name.split(' ')
            if difflib.get_close_matches(npc_name, name_parts, n=1, cutoff=0.6):
                possible_matches.append(npc)

        if possible_matches:
            matched_npc = possible_matches[0]
            print(f"Talking to {matched_npc.name}")
            self.dialogue_manager.start_conversation(matched_npc, player, self.quest_manager)
        else:
            print(f"No NPC named {npc_name} found.")

    def kill_enemy(self, player, enemy_type):
        """Simulate killing an enemy and update quest progress."""
        print(f"Player defeated a {enemy_type}!")

        # Debug: Print player data to ensure 'quests' exists
        print("Player data:", player)

        # Loop through player's active quests and update progress if the enemy is a target
        for quest_id in player.quests['active_quests']:
            self.quest_manager.update_quest_progress(quest_id, "kill", enemy_type)
            self.quest_manager.check_quest_completion(quest_id)

        player.save()

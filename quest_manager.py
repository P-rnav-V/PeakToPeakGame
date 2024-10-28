import json


class QuestManager:
    def __init__(self, quest_data_file='assets/quests.json'):
        try:
            with open(quest_data_file, 'r', encoding='utf-8') as file:
                self.quests = json.load(file)
        except FileNotFoundError:
            print(f"Error: Quest file not found at {quest_data_file}")
        except json.JSONDecodeError:
            print(f"Error: Failed to decode quests from {quest_data_file}")

    def get_quest_by_id(self, quest_id):
        """Retrieve a quest by its ID from available or completed quests."""

        for quest in self.quests:
            if quest == quest_id:
                return self.quests[quest]
        print(f"Quest with ID {quest_id} not found.")
        return None

    def update_quest_on_talk(self, npc_id, player):
        """Update talk objectives when the player talks to an NPC."""
        for quest in player.quests['active_quests']:
            for objective in quest['objectives']:
                if objective['type'] == 'talk' and objective['target'] == npc_id:
                    # Update quest progress
                    if objective['progress'] < objective['amount']:
                        objective['progress'] += 1
                        print(f"Progress updated: {objective['description']}")
                        # Check if quest is now complete
                        if objective['progress'] == objective['amount']:
                            print(f"Objective complete: {objective['description']}")
                    return

    def activate_quest(self, quest_id, player):
        """Activate a quest and add it to the player's active quests."""

        # Retrieve the quest by its ID from the quest manager
        quest = self.get_quest_by_id(quest_id)

        # Ensure the quest is found
        if quest is None:
            print(f"Quest with ID {quest_id} not found.")
            return  # Exit early if the quest doesn't exist

        # Ensure the quest has an id before activating it
        quest['id'] = quest_id  # Explicitly assign the quest_id to the quest

        # Debugging: Print current active quests before adding the new one
        print(f"Before adding: Current active quests: {[q['id'] for q in player.quests['active_quests']]}")

        # Check if the quest is already active in the player's active quests
        for q in player.quests['active_quests']:
            if q['id'] == quest_id:
                print(f"Quest '{quest_id}' is already active. Skipping activation.")
                return  # Prevent duplicate quest activation

        # Check if the quest is already completed
        for q in player.quests['completed_quests']:
            if q['id'] == quest_id:
                print(f"Quest '{quest_id}' has already been completed. Skipping activation.")
                return  # Prevent reactivating a completed quest

        # Set the quest status to 'active' and add it to the player's active quests
        quest['status'] = "active"
        player.quests['active_quests'].append(quest)

        # Debugging: Print active quests after adding the new one
        print(f"After adding: Current active quests: {[q['id'] for q in player.quests['active_quests']]}")

        # Save the player's data after updating quests
        player.save()
        print(f"Quest '{quest['name']}' activated successfully for the player.")

    def check_quest_objectives_met(self, quest_id):
        """Check if the player has met all the objectives of a quest."""
        quest = self.get_quest_by_id(quest_id)
        if not quest:
            return False

        objectives = quest.get('objectives', [])
        for objective in objectives:
            # Check "kill" objective
            if objective['type'] == 'kill' and objective['progress'] < objective['amount']:
                return False
            # Check "fetch" objective
            if objective['type'] == 'fetch' and objective['progress'] < objective['amount']:
                return False
            # Check "talk" objective
            if objective['type'] == 'talk' and objective['progress'] < objective['amount']:
                return False

        # All objectives met
        return True

    def complete_quest(self, quest_id, player):
        """Complete a quest and move it to the player's completed quests."""

        # Find the quest in the active quests list
        quest = next((q for q in player.quests['active_quests'] if q['id'] == quest_id), None)

        if not quest:
            print(f"Quest {quest_id} not found in active quests.")
            return

        # Move the quest from active to completed quests
        player.quests['active_quests'].remove(quest)
        player.quests['completed_quests'].append(quest)
        print(f"Quest '{quest['name']}' completed!")

        # Handle quest rewards (items, gold, experience)
        rewards = quest.get('rewards', {})

        # Give item rewards
        for item_name in rewards.get('items', []):
            player.inventory_manager.add_item(item_name, current_room=None)
            print(f"Received item: {item_name}")

        # Give gold reward
        gold_reward = rewards.get('gold', 0)
        if gold_reward > 0:
            player.gold += gold_reward
            print(f"Received {gold_reward} gold.")

        # Give experience reward
        exp_reward = rewards.get('experience', 0)
        if exp_reward > 0:
            player.experience += exp_reward
            print(f"Received {exp_reward} experience points.")

        # Save the player's updated state
        player.save()

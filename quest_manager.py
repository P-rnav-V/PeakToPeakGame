import json

class QuestManager:
    def __init__(self, quest_data_file='assets/quests.json'):
        with open(quest_data_file, 'r', encoding='utf-8') as file:
            self.quests = json.load(file)

    def get_quest_by_id(self, quest_id):
        """Retrieve quest details by quest_id."""
        if quest_id in self.quests:
            return self.quests[quest_id]
        print(f"Quest with id {quest_id} not found.")
        return None

    def activate_quest(self, quest_id, player):
        """Activate a quest and add it to the player's active quests."""
        if quest_id not in player.quests['active_quests'] and quest_id not in player.quests['completed_quests']:
            player.quests['active_quests'].append(quest_id)
            print(f"Quest '{quest_id}' activated!")
            player.save()

    def check_quest_objectives_met(self, quest_id):
        """Check if the player has met all the objectives of a quest."""
        quest = self.get_quest_by_id(quest_id)
        if not quest:
            return False

        objectives = quest.get('objectives', [])
        for objective in objectives:
            if objective['type'] == 'kill' and objective['progress'] < objective['amount']:
                return False
            if objective['type'] == 'fetch' and objective['progress'] < objective['amount']:
                return False

        # All objectives met
        return True

    def complete_quest(self, quest_id, player):
        """Complete a quest and move it to the player's completed quests."""
        if quest_id in player.quests['active_quests']:
            player.quests['active_quests'].remove(quest_id)
            player.quests['completed_quests'].append(quest_id)
            print(f"Quest '{quest_id}' marked as complete.")
            player.save()

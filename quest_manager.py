import json


class QuestManager:
    def __init__(self, player, quest_data_path):
        self.player = player
        self.quests = self.load_quest_data(quest_data_path)

    def load_quest_data(self, quest_data_path):
        with open(quest_data_path, 'r') as file:
            return json.load(file)

    def activate_quest(self, quest_id):
        if quest_id not in self.player.quests['active_quests']:
            self.player.quests['active_quests'].append(quest_id)
            self.quests[quest_id]["status"] = "in_progress"
            print(f"Quest '{self.quests[quest_id]['name']}' activated!")
            self.player.save()
        else:
            print(f"Quest '{self.quests[quest_id]['name']}' already activated!")



    def update_quest_progress(self, quest_id, objective_type, target, amount=1):
        quest = self.quests[quest_id]
        objectives = quest['objectives']
        for obj in objectives:
            if obj['type'] == objective_type and obj['target'] == target:
                obj['progress'] += amount
                if obj['progress'] >= obj['amount']:
                    obj['progress'] = obj['amount']  # Cap progress at the required amount
                    print(f"Objective '{objective_type} {target}' completed!")
                else:
                    print(f"Updated progress for '{objective_type} {target}': {obj['progress']}/{obj['amount']}")
                break

    def check_quest_completion(self, quest_id):
        """Check if all objectives of a quest are completed."""
        quest = self.quests[quest_id]
        if all(obj['progress'] == obj['amount'] for obj in quest['objectives']):
            print(f"Quest '{quest['name']}' completed!")
            self.complete_quest(quest_id)  # Move to completed quests
            return True
        return False

    def complete_quest(self, quest_id):
        """Move the quest from active to completed quests and grant rewards."""
        if quest_id in self.player.quests['active_quests']:
            self.player.quests['active_quests'].remove(quest_id)
            self.player.quests['completed_quests'].append(quest_id)

            rewards = self.quests[quest_id]["rewards"]
            self.grant_rewards(rewards)

            self.quests[quest_id]["status"] = "completed"

        # After updating the player's data, save the player using the Player class
        self.player.save()

    def grant_rewards(self, rewards):
        self.player.gold += rewards.get('gold', 0)

        if 'items' in rewards:
            self.player.inventory.extend(rewards['items'])

        self.player.save()
